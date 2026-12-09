"""corpus_chunks_v1.jsonl → corpus_chunks_v2.jsonl : 정의 조항(법 제2조, 지침 제2조)을 호 단위로 나눈다.
PDF를 다시 읽지 않고 v1 조각에 corpus.split_definitions만 적용한다. (engine 폴더에서) python ..\\7_rag\\tools\\make_chunks_v2.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'engine'))
from corsia.rag import corpus as K  # noqa: E402

v1 = K.load(K.RAG_DIR / 'corpus_chunks_v1.jsonl')
v2 = K.split_definitions(v1)
K.save(v2, K.RAG_DIR / 'corpus_chunks_v2.jsonl')
print(f'v1 {len(v1)}개 → v2 {len(v2)}개')
for c in v2:
    if c['kind'] == '호':
        print(' ', c['id'], c['text'][:60])
