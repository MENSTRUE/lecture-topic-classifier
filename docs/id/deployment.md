# Panduan Deployment

## 1. Konfigurasi Lingkungan
Salin `.env.example` ke `.env` bila ingin mengubah `HOST`, `PORT`, `MODEL_PATH`, atau `FEATURIZER_PATH`.

## 2. Menjalankan Aplikasi Lokal / Single-Node
1. Jalankan `npm run build` di `frontend/` untuk membangun `frontend/dist/`.
2. Jalankan `uvicorn app.main:app --host 127.0.0.1 --port 8000` (atau `--host 0.0.0.0` di balik *reverse proxy* HTTPS).

## 3. Pertimbangan Keamanan & Readiness Checklist
- **Status:** Prototipe riset siap pakai lokal (*single-node CPU*).
- **Keamanan:** Teks dan CSV diproses di RAM tanpa ditulis ke disk; unggahan CSV dibatasi `2 MB` / `50` baris. Untuk eksposur publik, tambahkan HTTPS (TLS), pembatasan CORS spesifik domain, dan *rate limiting* di *reverse proxy*.
