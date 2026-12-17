# Backend AGENTS.md — Day 64: Lecture Topic Classifier

## Scope
FastAPI modular backend serving `models/text_featurizer.joblib` (train-only TF-IDF + TruncatedSVD) and `models/lecture_topic_classifier.onnx` (`svd_mlp_pytorch`, Opset 17) on CPU.

## Rules
- Never fabricate predictions or bypass `models/lecture_topic_classifier.onnx`.
- Never write user-submitted lecture notes or abstracts to disk.
- Keep `POST /api/classify`, `POST /api/classify/batch`, `POST /api/classify/csv`, `GET /api/health`, `GET /api/metrics`, `GET /api/presets`, and `/api/history*` schemas backward-compatible with `frontend/src/types/api.ts`.
- Run `pytest backend/tests -v` after any backend modification.
