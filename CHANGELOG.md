# Changelog

## [0.1.0] - 2026-12-27

Initial public release, published 2026-12-27.

Repository created: 2026-08-02. First commit committer date: 2026-06-12, which predates repository creation and is labelled here for honesty, not as the release date.

### Added

- Python reranking simulation with Jaccard token overlap plus exact phrase bonus, top K truncation, and empty query fallback
- Three unit tests covering reranking, empty query fallback, and top K truncation, all passing when checked on 2026-12-27
- Professional README and community files, with verified limitations including no semantics, negation blindness, length bias, and unvalidated top_k
