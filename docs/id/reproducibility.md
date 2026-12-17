# Reproduksibilitas, Backup & Disaster Recovery

## 1. Menjalankan Inferensi Tanpa Training Ulang (CPU Lokal)
Seluruh artefak siap inferensi (`models/lecture_topic_classifier.onnx` dan `models/text_featurizer.joblib`) sudah tersedia di repository GitHub:

```powershell
git clone https://github.com/MENSTRUE/lecture-topic-classifier.git
Set-Location lecture-topic-classifier
pip install -r backend\requirements.txt
python scripts\verify_repo.py

$env:PYTHONPATH = "$PWD\backend"
pytest backend\tests -v

Set-Location frontend
npm install
npm run build
Set-Location ..

$env:PYTHONPATH = "$PWD\backend"
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

## 2. Verifikasi Checksum SHA-256
```powershell
Get-FileHash models\lecture_topic_classifier.onnx, models\text_featurizer.joblib, models\svd_mlp_pytorch.pt, models\tfidf_logreg.joblib, models\model_metadata.json -Algorithm SHA256
```
Cocokkan nilai hash dengan `reports/artifact_manifest.json`.

## 3. Reproduksi Pelatihan Ulang (Kaggle GPU)
1. Unduh ulang kedua dataset asli (`spsayakpaul/arxiv-paper-abstracts` dan `shree0910/arxiv-aiml-research-papers-20252026`).
2. Jalankan `notebooks/day64_lecture_topic_classifier.ipynb` di Kaggle GPU (`Tesla T4`) dengan `seed = 42`.
3. Ekstrak `day64_lecture_topic_classifier_artifacts.zip` ke root repo.

## 4. Strategi Backup & Pemulihan Bencana
- **Kode, Model ONNX, Featurizer & Laporan:** Ter-backup penuh di GitHub (`https://github.com/MENSTRUE/lecture-topic-classifier.git`, branch `main`).
- **Pemulihan Cepat (< 5 menit):** Cukup `git clone`, `pip install`, `npm run build`, dan jalankan `uvicorn` tanpa perlu GPU atau mengunduh ulang dataset mentah.
