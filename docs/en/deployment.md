# Deployment Guide

## 1. Environment Configuration
Copy `.env.example` to `.env` if overriding `HOST`, `PORT`, `MODEL_PATH`, or `FEATURIZER_PATH`.

## 2. Running Locally / Single-Node
1. Run `npm run build` in `frontend/` to generate `frontend/dist/`.
2. Start `uvicorn app.main:app --host 127.0.0.1 --port 8000` (or bind `0.0.0.0` behind a TLS reverse proxy).

## 3. Security & Readiness Checklist
- **Status:** Functional local CPU research prototype.
- **Security:** Text and CSV uploads are decoded in RAM with zero disk persistence and capped at `2 MB` / `50` rows. For public hosting, place behind HTTPS/TLS, restrict CORS origins, and add rate limiting.
