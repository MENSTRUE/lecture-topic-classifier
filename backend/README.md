# Backend — FastAPI & ONNX Runtime CPU Service

## Architecture
Modular FastAPI application under `backend/app/`:
- `core/config.py`: Path resolution for `models/`, `reports/`, and `frontend/dist/`.
- `core/topics.py`: Human-readable metadata for all 12 arXiv categories and 5 quick academic presets.
- `inference/onnx_topic_classifier.py`: Singleton loader for `models/text_featurizer.joblib` and `models/lecture_topic_classifier.onnx` (`CPUExecutionProvider`), softmax ranking, confidence guard, TF-IDF keyword extraction, and stage-by-stage latency telemetry.
- `services/history_service.py`: In-memory rolling session log (`maxlen = 200`) and CSV serializer (zero disk retention).
- `services/metrics_service.py`: Reads real JSON/CSV reports from `reports/`.
- `api/routes/`: `health.py`, `metrics.py`, `classify.py`.

## Endpoints
- `GET /api/health` — Model readiness, champion name, and 12 classes.
- `GET /api/metrics` — Validation, held-out test, per-class metrics, and ONNX metadata.
- `GET /api/presets` — 5 sample academic abstracts and topic catalog.
- `POST /api/classify` — Single text classification (`title`, `abstract`, `top_k`, `confidence_threshold`).
- `POST /api/classify/batch` — Up to 50 JSON items per request.
- `POST /api/classify/csv` — Multipart CSV upload (`<= 2 MB`, up to 50 rows).
- `GET /api/history`, `DELETE /api/history`, `GET /api/history/csv` — Manage and export routing history.

## Setup, Run & Tests (PowerShell)
```powershell
pip install -r backend\requirements.txt
$env:PYTHONPATH = "$PWD\backend"
pytest backend\tests -v
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```
