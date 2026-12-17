# Troubleshooting Guide

- **`ModuleNotFoundError: No module named 'app'`:**
  - *Cause:* `backend/` is not on `PYTHONPATH`.
  - *Fix:* Run `$env:PYTHONPATH = "$PWD\backend"` before invoking `uvicorn` or `pytest`.
- **`InconsistentVersionWarning` when loading `text_featurizer.joblib`:**
  - *Cause:* Minor `scikit-learn` version difference between Kaggle and local Windows.
  - *Fix:* Keep `scikit-learn>=1.5.0,<2.0` and verify parity via `python scripts\verify_repo.py`.
- **CSV Upload Rejected (`400 Bad Request`):**
  - *Cause:* Non-UTF-8 encoding, file over `2 MB`, or missing `title`/`abstract`/`text` column.
  - *Fix:* Save CSV as UTF-8 with `title,abstract` headers.
