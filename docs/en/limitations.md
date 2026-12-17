# Limitations & Claim Boundaries

1. **Minority-Class Imbalance:** Low-support test classes (`stat.ME: 12`, `cs.SE: 14`, `cs.HC: 9`) yield `0.30–0.40` F1.
2. **Single-Label Simplification:** Multi-label arXiv papers are mapped to one primary topic, mitigated operationally via **Top-3 Recommendations (`95.61%` Top-3 Acc)**.
3. **Domain & Language Scope:** Trained on English arXiv CS/Statistics abstracts; Indonesian lecture notes or non-CS disciplines are out-of-domain.
4. **Near-Duplicates:** Exact MD5 deduplication does not filter minor textual revisions across arXiv versions.
5. **Claim Boundaries:** Does not claim campus LMS production readiness, audio ASR, or abstractive summarization.
