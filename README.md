# Custom Cross-Encoder Re-ranker: Reranking Simulation in Python

A small Python simulation of the cross-encoder reranking stage in a RAG pipeline. It scores query and document pairs with Jaccard token overlap plus an exact phrase bonus, then returns the top K. It is a teaching model of the interface, not a transformer model.

Full write-up: https://muhammadrauf.com/cross-encoder-reranker-rag-python/

## Features

- Document and CrossEncoderReRanker classes with a stable rerank(query, documents, top_k) interface
- Jaccard token overlap plus a 0.5 exact phrase bonus, scores from 0.0 to 1.5
- Top K truncation after descending sort
- Empty query fallback to the initial retriever score order
- Zero overlap documents sink to the bottom in original relative order
- Standard library only at runtime, re and typing

## Installation

Requires Python 3.9 or newer. Clone the repository:

```bash
git clone https://github.com/muhammadrauf786/Custom-Cross-Encoder-Re-ranker.git
cd Custom-Cross-Encoder-Re-ranker
python src/re_ranker.py
```

pytest 8.0.0 is pinned in requirements.txt for the test suite. The tests also run under unittest with no install.

## Usage

```python
from src.re_ranker import CrossEncoderReRanker, Document

candidates = [
    Document("d1", "Python is a programming language used for AI.", 0.9),
    Document("d2", "An introduction to artificial intelligence algorithms.", 0.8),
    Document("d3", "I love playing guitar and making music.", 0.5),
]

results = CrossEncoderReRanker().rerank("artificial intelligence", candidates, top_k=2)
for r in results:
    print(r["doc_id"], round(r["score"], 3), r["content"])
```

Verified demo output: d2 first with score 0.833, d1 second with score 0.000. The abbreviation AI shares no token with the query, so it earns nothing.

## Configuration

No environment variables and no model files. The only settings are the query, the document list with initial scores, and top_k, default 5.

## Testing

```bash
python -m unittest discover -s tests -v
```

Three tests: reranking promotes the exact phrase document, empty query falls back to initial score, and top_k truncates. All three passed when checked on 2026-12-27.

## Limitations

- No transformer, no embeddings, no semantics. Synonyms, abbreviations, and paraphrases score zero.
- Negation is ignored. A document refusing refunds nearly ties one granting them.
- Jaccard union creates strong length bias against long documents.
- Score range is 0.0 to 1.5 and is not a probability. Do not threshold it as confidence.
- Token sets discard frequency and order, while the phrase bonus rewards repeated query terms.
- The initial retriever score is ignored on the normal path. There is no score fusion.
- The empty query fallback returns dictionaries without a content key.
- top_k is unvalidated. Zero returns an empty list and a negative value returns all but the last items.
- For production, keep this interface and replace the scorer with a real cross-encoder model, then evaluate with labelled queries.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. See [LICENSE](LICENSE). Copyright holder as stated in the LICENSE file.

Maintainer: Muhammad Rauf. Related work: https://muhammadrauf.com/ai-solutions/
