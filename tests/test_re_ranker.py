import unittest
from src.re_ranker import CrossEncoderReRanker, Document

class TestCrossEncoderReRanker(unittest.TestCase):
    def setUp(self):
        self.reranker = CrossEncoderReRanker()

    def test_reranking(self):
        docs = [
            Document("d1", "The quick brown fox jumps over the lazy dog", 0.9),
            Document("d2", "A fast brown fox", 0.5)
        ]
        
        # "fast brown fox" is exactly in d2. It should score higher than d1 for this query.
        query = "fast brown fox"
        results = self.reranker.rerank(query, docs)
        
        self.assertEqual(results[0]["doc_id"], "d2")
        self.assertTrue(results[0]["score"] > results[1]["score"])

    def test_empty_query(self):
        docs = [
            Document("d1", "A", 0.1),
            Document("d2", "B", 0.9)
        ]
        results = self.reranker.rerank("", docs)
        # Should fallback to initial score sorting
        self.assertEqual(results[0]["doc_id"], "d2")
        self.assertEqual(results[1]["doc_id"], "d1")

    def test_top_k(self):
        docs = [
            Document("d1", "A", 0.1),
            Document("d2", "B", 0.2),
            Document("d3", "C", 0.3)
        ]
        results = self.reranker.rerank("A B C", docs, top_k=2)
        self.assertEqual(len(results), 2)

if __name__ == "__main__":
    unittest.main()
