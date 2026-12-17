# Notebooks — Day 64: Lecture Topic Classifier

## Inventory
- `day64_lecture_topic_classifier.ipynb`: End-to-end reproducible Kaggle GPU (`Tesla T4`, Python `3.13.16`, PyTorch `2.11.0+cu130`) experiment notebook.

## Execution Pipeline & Reproducibility
1. **Environment & Seed (`seed = 42`):** Pins `random`, `numpy`, `torch`, and `PYTHONHASHSEED`; writes `reports/experiment_config.json`.
2. **Multi-Source Discovery & MD5 Deduplication:** Scans `/kaggle/input/datasets/wafabila/day-64-dataset/day64_lecture_topic_classifier` (`arxiv_abstracts_multilabel` + `arxiv_aiml_7700`), removes `66,702` exact MD5 duplicates, selects Top-12 topics (`8,651` clean unique documents), and writes `reports/dataset_audit.json` & `reports/auxiliary_sources_audit.json`.
3. **Stratified Split (`70/15/15`):** Creates disjoint `train` (`6,055`), `val` (`1,298`), and `test` (`1,298`) splits (`reports/split_summary.csv`, `reports/leakage_audit.json`).
4. **Train-Only Featurization & 4-Model Benchmark:** Fits `TfidfVectorizer(15000)` + `TruncatedSVD(192)` strictly on train; benchmarks `baseline_majority`, `tfidf_logreg`, `tfidf_sgd_log`, and `svd_mlp_pytorch` on Validation Macro-F1 (`0.6652` champion).
5. **Held-Out Test & ONNX Export:** Evaluates `svd_mlp_pytorch` once on test (`Macro-F1 = 0.6184`, `Top-3 Acc = 0.9561`), exports `models/lecture_topic_classifier.onnx` (`opset=17`, `diff = 2.98e-07`, `0.03 ms` CPU), generates SHA-256 `reports/artifact_manifest.json`, and packages `day64_lecture_topic_classifier_artifacts.zip`.
