import re
from typing import List, Dict

class Document:
    def __init__(self, doc_id: str, content: str, initial_score: float = 0.0):
        self.doc_id = doc_id
        self.content = content
        self.initial_score = initial_score

class CrossEncoderReRanker:
    def _tokenize(self, text: str) -> set:
        text = text.lower()
        return set(re.findall(r'\b\w+\b', text))

    def _simulate_cross_attention_score(self, query: str, doc: str) -> float:
        """
        Simulates deep cross-attention by combining Jaccard similarity
        with exact phrase match bonuses.
        """
        query_tokens = self._tokenize(query)
        doc_tokens = self._tokenize(doc)

        if not query_tokens or not doc_tokens:
            return 0.0

        intersection = query_tokens.intersection(doc_tokens)
        union = query_tokens.union(doc_tokens)
        
        jaccard = len(intersection) / len(union) if union else 0.0
        
        # Exact phrase bonus (simulating cross-attention phrase understanding)
        phrase_bonus = 0.0
        if query.lower().strip() in doc.lower():
            phrase_bonus = 0.5
            
        return jaccard + phrase_bonus

    def rerank(self, query: str, documents: List[Document], top_k: int = 5) -> List[Dict]:
        """
        Re-ranks an initial list of documents against the query.
        """
        if not query.strip():
            # If no query, just return original sorted by initial score
            sorted_docs = sorted(documents, key=lambda d: d.initial_score, reverse=True)
            return [{"doc_id": d.doc_id, "score": d.initial_score} for d in sorted_docs[:top_k]]
            
        scored_results = []
        for doc in documents:
            score = self._simulate_cross_attention_score(query, doc.content)
            scored_results.append({
                "doc_id": doc.doc_id,
                "score": score,
                "content": doc.content
            })
            
        # Sort descending by the new re-ranked score
        sorted_results = sorted(scored_results, key=lambda x: x["score"], reverse=True)
        return sorted_results[:top_k]

if __name__ == "__main__":
    docs = [
        Document("d1", "Python is a programming language used for AI.", 0.9),
        Document("d2", "An introduction to artificial intelligence algorithms.", 0.8),
        Document("d3", "I love playing guitar and making music.", 0.5)
    ]
    
    query = "artificial intelligence"
    reranker = CrossEncoderReRanker()
    
    results = reranker.rerank(query, docs, top_k=2)
    
    print(f"Query: '{query}'")
    print("Re-ranked Results:")
    for r in results:
        print(f"Doc: {r['doc_id']}, Score: {r['score']:.3f}, Content: {r['content']}")
