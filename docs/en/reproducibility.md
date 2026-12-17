# Reproducibility, Backup & Disaster Recovery

## 1. Running Inference Without Retraining (Local CPU)
Inference-ready artifacts (`models/lecture_topic_classifier.onnx` and `models/text_featurizer.joblib`) are tracked directly in GitHub:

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

## 2. SHA-256 Checksum Verification
```powershell
Get-FileHash models\lecture_topic_classifier.onnx, models\text_featurizer.joblib, models\svd_mlp_pytorch.pt, models\tfidf_logreg.joblib, models\model_metadata.json -Algorithm SHA256
```
Compare output hashes with `reports/artifact_manifest.json`.

## 3. Full Training Reproduction (Kaggle GPU)
1. Re-download both upstream datasets (`spsayakpaul/arxiv-paper-abstracts` and `shree0910/arxiv-aiml-research-papers-20252026`).
2. Run `notebooks/day64_lecture_topic_classifier.ipynb` on Kaggle GPU (`Tesla T4`) with `seed = 42`.
3. Extract `day64_lecture_topic_classifier_artifacts.zip` into the repository root.

## 4. Backup & Disaster Recovery
- **Code, ONNX Model, Featurizer & Reports:** Backed up on GitHub (`https://github.com/MENSTRUE/lecture-topic-classifier.git`, `main` branch).
- **Fast Recovery (< 5 minutes):** Clone the repository, install dependencies, build frontend, and start Uvicorn on any CPU machine without GPU or raw dataset downloads.
