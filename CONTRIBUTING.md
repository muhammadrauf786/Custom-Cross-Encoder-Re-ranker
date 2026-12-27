# Contributing

Thanks for your interest in the Custom Cross-Encoder Re-ranker simulation.

## Setup

- Python 3.9 or newer
- Clone the repo and run `python -m unittest discover -s tests -v`

## Process

- Open an issue first for scoring changes, result shape changes, or a real model backend.
- Every behaviour change needs tests, including synonyms, negation, long documents, ties, empty query, and invalid top_k.
- Keep the simulation honest. Never describe heuristic scores as model relevance or probabilities.
- Keep runtime dependencies at zero unless a real model backend is added behind an optional extra.
- One focused change per pull request, with test output in the description.
