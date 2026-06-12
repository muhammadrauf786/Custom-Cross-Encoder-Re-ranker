# Custom Cross-Encoder Re-ranker

![License](https://img.shields.io/badge/license-MIT-blue.svg)

This repository implements a simulated **Cross-Encoder Re-ranker** in Python. In a two-stage Retrieval-Augmented Generation (RAG) pipeline, an initial retriever fetches a broad set of candidates (e.g., top 100), and a Re-ranker processes `(Query, Document)` pairs through deep attention to re-order the top K documents with maximum semantic accuracy.

> **White-Hat Educational Disclaimer:** This tool simulates re-ranking logic using token-overlap heuristics for educational purposes, mimicking the behavior of models like `ms-marco-MiniLM-L-6-v2`. It complies fully with GitHub's Terms of Service and Community Guidelines. 

## Features
- **Heuristic Cross-Attention:** Uses a combination of Jaccard token overlap and exact phrase matching to simulate cross-attention semantic scores.
- **Top-K Truncation:** Processes an initial list and returns only the highly refined `top_k` documents.
- **Fallback Logic:** If the user query is empty, gracefully falls back to the initial retriever's sorting order.

## Setup
1. Clone the repository.
2. (Optional) Install `pytest`:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
Run the script to test the re-ranking simulation:
```bash
python src/re_ranker.py
```

Run tests using:
```bash
pytest tests/
```

## License
MIT License. See the `LICENSE` file for details.
