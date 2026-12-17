# Dataset Provenance & Dataset Card — Day 64

## 1. Verified Original Upstream Datasets
This project combines two public arXiv datasets from Kaggle into the notebook input bundle `wafabila/day-64-dataset`:

1. **arXiv Paper Abstracts (`arxiv_abstracts_multilabel`)**
   - **Original URL:** https://www.kaggle.com/datasets/spsayakpaul/arxiv-paper-abstracts
   - **Files & Volume:** `arxiv_data.csv` (`51,774` rows; `titles`, `summaries`, `terms`) and `arxiv_data_210930-054931.csv` (`56,181` rows; `titles`, `abstracts`, `terms`).
2. **7700+ Latest ArXiv AI/ML Research Papers 2025–2026 (`arxiv_aiml_7700`)**
   - **Original URL:** https://www.kaggle.com/datasets/shree0910/arxiv-aiml-research-papers-20252026
   - **Files & Volume:** `arxiv_ai_ml_papers.csv` (`7,701` rows; `title`, `abstract`, `primary_category`).
3. **Combined Kaggle Notebook Bundle:** `/kaggle/input/datasets/wafabila/day-64-dataset/day64_lecture_topic_classifier`.

## 2. Audit, Deduplication & Data Split
- **Total Raw Rows:** `115,656` combined rows.
- **Pre-Split MD5 Deduplication:** **`66,702` exact binary duplicates removed** (primarily overlap between `arxiv_data.csv` and `arxiv_data_210930-054931.csv`).
- **Clean Unique Corpus Used:** `8,651` documents across the Top-12 topics (`min_class_samples = 30`, `max_total_rows = 20,000` cap with up to `1,666` per class).
- **Stratified Split (`seed = 42`):** Train `6,055` (70%), Validation `1,298` (15%), Held-Out Test `1,298` (15%).

## 3. Licensing, Storage & Re-Acquisition
- **License:** Exact upstream license terms are **not formally recorded** in `reports/dataset_audit.json`; inspect both Kaggle dataset pages above prior to commercial use.
- **Storage:** `datasets/` is excluded via `.gitignore` and never committed to Git.
- **Re-Acquisition:** Download both datasets from the Kaggle links above (or via Kaggle CLI) and organize them under `arxiv_abstracts_multilabel/` and `arxiv_aiml_7700/`.
