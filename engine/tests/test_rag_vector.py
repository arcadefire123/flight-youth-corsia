"""
임베딩·벡터 DB 검색 단위시험  (corsia/rag/vector.py, rag_eval.py --compare)
    python tests/test_rag_vector.py

확인하는 것
  1. 조각 전부가 벡터 DB에 모두 저장되고, 두 번째 실행은 다시 만들지 않고 저장본을 쓰는지
  2. 조각이 바뀌면(지문 불일치) 자동으로 다시 만드는지
  3. search(질문, k)가 search.Index와 같은 모양(조각, 점수, 사유)으로 k개를 돌려주는지
  4. 하이브리드(RRF)가 두 방식 중 하나에서라도 상위인 조각을 끌어올리는지
  5. rag_eval.py --compare 가 세 방식 표와 compare.md 를 만드는지
  7. 정의 질문(「○○란 무엇」)은 그 용어의 정의 조각이 TF-IDF 1위, 하이브리드에서도 맨 앞에 고정되는지
  6. 정의 조항이 호 단위로 나뉘고(법·지침 제2조 각 7호), 원문 글자가 빠지지 않는지 (chromadb 없어도 실행)

진짜 임베딩 모델은 내려받지 않는다(글자 조각을 해시로 접은 가짜 임베딩). chromadb가 없으면 건너뛴다.
"""
import hashlib
import io
import math
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

try:
    import chromadb  # noqa: F401
    HAVE_CHROMA = True
except ImportError:
    HAVE_CHROMA = False

from corsia.rag import corpus as K  # noqa: E402
from corsia.rag.search import Index, grams  # noqa: E402

QA = K.RAG_DIR / 'qa_testset_v1.xlsx'


def fake_embedder(dim=256):
    def embed(texts, kind):
        out = []
        for t in texts:
            v = [0.0] * dim
            for g in grams(t):
                v[int(hashlib.md5(g.encode('utf-8')).hexdigest(), 16) % dim] += 1.0
            n = math.sqrt(sum(x * x for x in v)) or 1.0
            out.append([x / n for x in v])
        embed.calls += len(texts)
        return out
    embed.calls = 0
    embed.model_name = 'fake-hash-256'
    return embed


@unittest.skipUnless(HAVE_CHROMA, 'chromadb 없음 (pip install -r requirements-rag.txt)')
class VectorTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp())
        cls.chunks = K.load()

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def test_1_build_and_reuse(self):
        from corsia.rag.vector import VectorIndex
        e = fake_embedder()
        v1 = VectorIndex(self.chunks, db_dir=self.tmp / 'db', embed_fn=e, verbose=False)
        self.assertTrue(v1.built)
        self.assertEqual(v1.col.count(), len(self.chunks))
        before = e.calls
        v2 = VectorIndex(self.chunks, db_dir=self.tmp / 'db', embed_fn=e, verbose=False)
        self.assertFalse(v2.built)
        self.assertEqual(e.calls, before)          # 조각은 다시 임베딩하지 않음

    def test_2_rebuild_when_chunks_change(self):
        from corsia.rag.vector import VectorIndex
        e = fake_embedder()
        VectorIndex(self.chunks, db_dir=self.tmp / 'db2', embed_fn=e, verbose=False)
        changed = [dict(c) for c in self.chunks[:-1]]
        v = VectorIndex(changed, db_dir=self.tmp / 'db2', embed_fn=e, verbose=False)
        self.assertTrue(v.built)
        self.assertEqual(v.col.count(), len(changed))

    def test_3_search_shape(self):
        from corsia.rag.vector import VectorIndex
        v = VectorIndex(self.chunks, db_dir=self.tmp / 'db', embed_fn=fake_embedder(), verbose=False)
        hits = v.search('배출량보고서 제출 기한은 언제인가요', k=5)
        self.assertEqual(len(hits), 5)
        for c, s, why in hits:
            self.assertIn(c['id'], {x['id'] for x in self.chunks})
            self.assertIsInstance(s, float)
            self.assertEqual(why, '임베딩')
        self.assertEqual([h[1] for h in hits], sorted([h[1] for h in hits], reverse=True))

    def test_4_hybrid_rrf(self):
        from corsia.rag.vector import HybridIndex

        class Fixed:
            def __init__(self, order, chunks):
                self.order, self.by = order, {c['id']: c for c in chunks}

            def search(self, q, k=5):
                return [(self.by[i], 1.0, 'x') for i in self.order[:k]]
        ids = [c['id'] for c in self.chunks[:6]]
        a = Fixed([ids[0], ids[1], ids[2]], self.chunks)
        b = Fixed([ids[3], ids[1], ids[4]], self.chunks)
        top = [c['id'] for c, _s, _w in HybridIndex(a, b).search('q', k=3)]
        self.assertEqual(top[0], ids[1])            # 두 방식 모두 2위 → 합산 1위
        self.assertEqual(set(top[1:]), {ids[0], ids[3]})

    def test_5_compare_cli(self):
        if not QA.exists():
            self.skipTest('7_rag/qa_testset_v1.xlsx 없음')
        import rag_eval
        e = fake_embedder()
        with mock.patch('corsia.rag.vector.st_embedder', return_value=e), \
                mock.patch('corsia.rag.vector.DB_DIR', self.tmp / 'db3'):
            rag_eval.make_index.__defaults__[0].clear()
            from corsia.rag import vector as V
            orig = V.VectorIndex.__init__

            def init(self_, chunks, **kw):
                kw['db_dir'] = self.tmp / 'db3'
                kw['verbose'] = False
                orig(self_, chunks, **kw)
            with mock.patch.object(V.VectorIndex, '__init__', init):
                buf = io.StringIO()
                with redirect_stdout(buf):
                    rc = rag_eval.main(['--qa', str(QA), '--compare', '--out', str(self.tmp / 'runs')])
        rag_eval.make_index.__defaults__[0].clear()
        out = buf.getvalue()
        self.assertEqual(rc, 0, out)
        for kd in ('tfidf', 'embed', 'hybrid'):
            self.assertIn(f'| {kd} |', out)
        md = list((self.tmp / 'runs').glob('*_retrieval-compare/compare.md'))
        self.assertEqual(len(md), 1)
        self.assertIn('검색 방식 비교', md[0].read_text(encoding='utf-8'))


class DefinitionSplitTest(unittest.TestCase):
    def test_6_split_definitions(self):
        v1 = K.load(K.RAG_DIR / 'corpus_chunks_v1.jsonl')
        v2 = K.load()
        self.assertEqual(v2, K.split_definitions(v1))                  # 저장된 v2 = v1에 나누기를 적용한 결과
        items = [c for c in v2 if c['kind'] == '호']
        self.assertEqual(sorted({c['id'].split('제2조')[0] for c in items}), ['법 ', '지침 '])
        self.assertEqual(len(items), 14)
        self.assertNotIn('지침 제2조', {c['id'] for c in v2})          # 뭉친 원래 조각은 없어짐
        by = {c['id']: c for c in v2}
        self.assertIn('적격연료', by['지침 제2조제2호']['text'])
        self.assertIn('1월 1일', by['지침 제2조제6호']['text'])
        whole = next(c for c in v1 if c['id'] == '지침 제2조')['text']
        for c in items:
            if c['id'].startswith('지침'):
                self.assertIn(c['text'].split('다음과 같다. ', 1)[1], whole)   # 원문 그대로
        self.assertEqual(K.unit_of('지침 제2조제2호'), ('지침', '2'))

    def test_7_definition_question(self):
        from corsia.rag.vector import HybridIndex
        idx = Index(K.load())
        for q, gold in [('CORSIA 적격연료란 무엇을 말하나요?', '지침 제2조제2호'), ('연료 급유량이란 무엇인가요', '지침 제2조제3호'),
                        ('항공기운영자란?', '법 제2조제4호'), ('이행연도의 뜻은?', '지침 제2조제6호')]:
            top = idx.search(q, k=3)
            self.assertEqual((top[0][0]['id'], top[0][2]), (gold, '정의 질문'), q)
            self.assertEqual(sum(1 for c, _s, w in top if w == '정의 질문'), 1, q)      # 용어가 맞는 정의만
        self.assertNotIn('정의 질문', [w for _c, _s, w in idx.search('배출량보고서는 언제까지 내나요?', k=5)])

        class Other:                                   # 정의 조각을 전혀 못 찾는 다른 방식
            def search(self, q, k=5):
                return [(c, 1.0, '임베딩') for c, _s, _w in idx.search('적격연료 사용신고서 작성', k=k) if c['kind'] != '호']
        top = HybridIndex(idx, Other()).search('CORSIA 적격연료란 무엇을 말하나요?', k=5)
        self.assertEqual((top[0][0]['id'], top[0][2]), ('지침 제2조제2호', '규칙 고정'))


if __name__ == '__main__':
    unittest.main(verbosity=2)
