"""임베딩 + 벡터 DB 검색 (7단계 RAG 선택 확장).

글자 조각 TF-IDF(search.py)는 글자가 겹치는 정도로 찾기 때문에 뜻은 같고 표현이 다른 질문을 놓칠 수 있다.
여기서는 법령 조각(v2 419개)을 임베딩 모델로 숫자 목록(벡터)으로 바꿔 벡터 DB(Chroma)에 저장해 두고,
질문도 같은 모델로 바꿔 뜻이 가장 가까운 조각을 찾는다.

- VectorIndex: 임베딩 검색. search.Index와 같은 search(query, k) 모양이라 rag_eval·answer에 그대로 꽂힌다.
- HybridIndex: TF-IDF 순위와 임베딩 순위를 RRF(순위 역수 합)로 섞는다. 두 점수의 크기가 달라도 순위만 쓰므로 공정하다.

필요한 패키지(선택): pip install -r requirements-rag.txt  (sentence-transformers, chromadb)
처음 실행 때 임베딩 모델을 인터넷에서 한 번 내려받고, 벡터는 7_rag/vectordb/ 에 저장해 다음부터 다시 만들지 않는다.
"""
import hashlib
import re
from pathlib import Path

from . import corpus as K

DEFAULT_MODEL = 'intfloat/multilingual-e5-small'   # 다국어(한국어 포함) 임베딩, 약 470MB, CPU로 충분
DB_DIR = K.RAG_DIR / 'vectordb'
RRF_K = 60          # RRF 상수(관례값). 순위 r의 점수 = 1/(RRF_K + r)
HYBRID_POOL = 50    # 섞기 전에 방식별로 상위 몇 개까지 볼지
PIN_MAX = 2         # 규칙 신호(「제N조」 직접 언급, 정의 질문)로 올라온 조각을 맨 앞에 고정할 최대 개수
RULE_REASONS = ('직접 언급', '정의 질문')
BATCH = 64


def st_embedder(model_name=DEFAULT_MODEL):
    """sentence-transformers 임베딩 함수. fn(texts, kind) → [[float]] (kind: 'query' | 'passage').
    e5 계열은 질문에 「query: 」, 조각에 「passage: 」를 붙여야 성능이 제대로 나온다."""
    try:
        from sentence_transformers import SentenceTransformer
    except ImportError as exc:
        raise SystemExit('임베딩 검색에는 sentence-transformers가 필요합니다: pip install -r requirements-rag.txt') from exc
    model = SentenceTransformer(model_name)
    e5 = 'e5' in model_name.lower()

    def embed(texts, kind):
        if e5:
            texts = [f'{kind}: {t}' for t in texts]
        return model.encode(list(texts), normalize_embeddings=True, batch_size=32, show_progress_bar=False).tolist()

    embed.model_name = model_name
    return embed


def _fingerprint(chunks, model_name):
    h = hashlib.sha1(model_name.encode('utf-8'))
    for c in chunks:
        h.update(c['id'].encode('utf-8'))
        h.update(c['text'].encode('utf-8'))
    return h.hexdigest()[:16]


def _collection_name(model_name):
    return 'chunks_' + re.sub(r'[^0-9a-zA-Z]+', '_', model_name).strip('_')[:50]


class VectorIndex:
    """조각을 벡터 DB(Chroma)에 저장하고 뜻이 가까운 조각을 찾는다.
    조각이나 모델이 바뀌면(지문 불일치) 자동으로 다시 만들고, 같으면 저장된 벡터를 그대로 쓴다."""

    def __init__(self, chunks, model_name=DEFAULT_MODEL, db_dir=DB_DIR, embed_fn=None, rebuild=False, verbose=True):
        try:
            import chromadb
            from chromadb.config import Settings
        except ImportError as exc:
            raise SystemExit('벡터 DB에는 chromadb가 필요합니다: pip install -r requirements-rag.txt') from exc
        self.chunks = chunks
        self.by_id = {c['id']: c for c in chunks}
        self.embed = embed_fn or st_embedder(model_name)
        self.model_name = getattr(self.embed, 'model_name', model_name)
        Path(db_dir).mkdir(parents=True, exist_ok=True)
        client = chromadb.PersistentClient(path=str(db_dir), settings=Settings(anonymized_telemetry=False))
        name = _collection_name(self.model_name)
        fp = _fingerprint(chunks, self.model_name)
        col = None
        if not rebuild:
            try:
                col = client.get_collection(name)
            except Exception:
                col = None
        if col is not None and (col.metadata or {}).get('fp') == fp and col.count() == len(chunks):
            self.built = False                     # 저장된 벡터 재사용
        else:
            try:
                client.delete_collection(name)
            except Exception:
                pass
            col = client.create_collection(name, metadata={'hnsw:space': 'cosine', 'fp': fp, 'model': self.model_name})
            if verbose:
                print(f'벡터 DB 만드는 중: 조각 {len(chunks)}개 → {self.model_name} (처음 한 번만)')
            for i in range(0, len(chunks), BATCH):
                part = chunks[i:i + BATCH]
                col.add(ids=[c['id'] for c in part], embeddings=self.embed([c['text'] for c in part], 'passage'),
                        documents=[c['text'] for c in part], metadatas=[{'doc': c['doc'], 'unit': c['unit']} for c in part])
            self.built = True
        self.col = col

    def search(self, query, k=5):
        """(조각, 점수, '임베딩') 목록. 점수 = 코사인 유사도(1 - 코사인 거리)"""
        r = self.col.query(query_embeddings=self.embed([query], 'query'), n_results=min(k, len(self.chunks)))
        return [(self.by_id[i], round(1 - d, 4), '임베딩') for i, d in zip(r['ids'][0], r['distances'][0])]


class HybridIndex:
    """TF-IDF와 임베딩 순위를 RRF로 합친다: 점수 = Σ 1/(RRF_K + 순위).
    다만 규칙 신호(질문이 조문 번호를 직접 말함, 「○○란」 정의 질문)로 올라온 조각은 최대 PIN_MAX개를 맨 앞에 고정한다.
    순위만 합치면 한쪽 방식에만 나온 조각은 두 방식 모두에 나온 조각에 밀리기 때문(평가 13번 사례)."""

    def __init__(self, *indexes, pool=HYBRID_POOL):
        self.indexes, self.pool = indexes, pool

    def search(self, query, k=5):
        score, chunk, pinned = {}, {}, []
        for idx in self.indexes:
            for rank, (c, _s, why) in enumerate(idx.search(query, k=self.pool), 1):
                score[c['id']] = score.get(c['id'], 0.0) + 1.0 / (RRF_K + rank)
                chunk[c['id']] = c
                if why in RULE_REASONS and c['id'] not in pinned and len(pinned) < PIN_MAX:
                    pinned.append(c['id'])
        rest = [i for i in sorted(score, key=lambda i: -score[i]) if i not in pinned]
        top = (pinned + rest)[:k]
        return [(chunk[i], round(score[i], 5), '규칙 고정' if i in pinned else '하이브리드') for i in top]
