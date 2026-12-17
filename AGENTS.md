# AGENTS.md — Operational Rules for Coding Agents (Day 64: Lecture Topic Classifier)

## 1. Project Context & Objectives
**Lecture Topic Classifier Studio** (Day 64 of *100 Days of Projects*) routes English academic titles and lecture abstracts across 12 arXiv categories using a train-only `TfidfVectorizer (15,000) + TruncatedSVD (192)` featurizer (`models/text_featurizer.joblib`) and a PyTorch MLP champion exported to ONNX Opset 17 (`models/lecture_topic_classifier.onnx`), served via FastAPI and React + TypeScript on CPU.

## 2. Source-of-Truth Priority
1. `reports/test_metrics.json`, `reports/test_per_class_metrics.csv`, `reports/validation_comparison.csv`, `reports/validation_selection.json`, `reports/dataset_audit.json`, `reports/auxiliary_sources_audit.json`, `reports/leakage_audit.json`, `reports/onnx_validation.json`, and `reports/artifact_manifest.json`.
2. `models/lecture_topic_classifier.onnx`, `models/text_featurizer.joblib`, `models/svd_mlp_pytorch.pt`, `models/tfidf_logreg.joblib`, and `models/model_metadata.json`.
3. `notebooks/day64_lecture_topic_classifier.ipynb`.
4. `backend/` and `frontend/` source code.

## 3. Existing Repository Structure & Filesystem Invariants
- Preserve top-level directories: `notebooks/`, `models/`, `reports/`, `assets/`, `backend/`, `frontend/`, `docs/`, `scripts/`.
- Never create or commit a `datasets/` folder.
- Never overwrite experimental artifacts in `models/` or `reports/` unless a full reproducible retraining is explicitly requested.
- Keep `backend/AGENTS.md` and `frontend/AGENTS.md` aligned with this root file.

## 4. Before–Now–Next
- **Before:** Majority baseline (`Val Macro-F1 = 0.0269`) and raw multi-CSV corpus containing `66,702` exact MD5 duplicates.
- **Now:** Clean `8,651`-document corpus (`12` classes), `svd_mlp_pytorch` champion (`Val Macro-F1 = 0.6652`, `Test Macro-F1 = 0.6184`, `Test Top-3 Acc = 0.9561`), ONNX CPU export (`diff = 2.98e-07`, `0.03 ms` CPU), FastAPI + React studio (`5/5 pytest` passed, `verify_repo.py` passed).
- **Next:** True multi-label classification (`BCEWithLogitsLoss`), minority-class improvement (`stat.ME`, `cs.SE`, `cs.HC`), near-duplicate filtering, and Indonesian–English lecture support.

## 5. Dataset Handling, Leakage Prevention & Scientific Integrity
- Always attribute both upstream Kaggle sources (`spsayakpaul/arxiv-paper-abstracts` and `shree0910/arxiv-aiml-research-papers-20252026`) and the combined bundle (`wafabila/day-64-dataset`).
- Never fit `TfidfVectorizer` or `TruncatedSVD` on validation or test splits.
- Distinguish validation (`0.6652`) from held-out test (`0.6184`), primary Macro-F1 from Top-3 Accuracy (`0.9561`), and research prototype from production LMS deployment.
- Never fabricate metrics, predictions, or verified licenses not present in local evidence.

## 6. Coding Standards, API Contracts & Privacy
- **Backend (`backend/app/`):** Keep modular routes (`health`, `metrics`, `classify`), Pydantic validation, and zero-disk retention for submitted texts/CSVs.
- **Frontend (`frontend/src/`):** Keep strict TypeScript (`tsc && vite build`), live API integration only, and handle loading/error/empty states cleanly.
- **Testing:** Run `python scripts/verify_repo.py`, `pytest backend/tests -v`, and `npm run build` in `frontend/` before declaring any change complete.

## 7. Documentation Synchronization & Git Hygiene
- Maintain equal depth between `docs/id/` and `docs/en/`.
- Verify every relative Markdown link and image path (URL-encode spaces in filenames such as `%20`).
- Use Conventional Commits (`feat(day64): ...`, `docs(day64): ...`, `fix(day64): ...`).
- **Prohibited Actions:** Deleting `models/` or `reports/`, committing raw datasets or `.env` secrets, mocking ONNX inference in production routes, or claiming untested features as verified.
