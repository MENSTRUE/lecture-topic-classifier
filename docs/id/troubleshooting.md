# Panduan Pemecahan Masalah (`Troubleshooting`)

- **`ModuleNotFoundError: No module named 'app'`:**
  - *Penyebab:* Direktori `backend/` belum masuk `PYTHONPATH`.
  - *Solusi:* Jalankan `$env:PYTHONPATH = "$PWD\backend"` sebelum `uvicorn` atau `pytest`.
- **`InconsistentVersionWarning` saat memuat `text_featurizer.joblib`:**
  - *Penyebab:* Perbedaan versi minor `scikit-learn` antara lingkungan Kaggle dan Windows lokal.
  - *Solusi:* Pastikan `scikit-learn>=1.5.0,<2.0` terpasang; verifikasi integritas inferensi dengan `python scripts\verify_repo.py`.
- **CSV Upload ditolak (`400 Bad Request`):**
  - *Penyebab:* File bukan UTF-8, lebih dari 2 MB, atau tidak memiliki kolom `title`/`abstract`/`text`.
  - *Solusi:* Pastikan berkas `.csv` ber-encoding UTF-8 dengan header `title,abstract`.
