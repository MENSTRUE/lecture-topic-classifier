# Scripts — Repository & Model Verification

- `scripts/verify_repo.py`: Checks that all 8 required project folders exist, confirms no forbidden `datasets/` folder is present, reads `reports/test_metrics.json`, loads `models/text_featurizer.joblib` and `models/lecture_topic_classifier.onnx`, and executes a real CPU dummy inference verifying output shape `(1, 12)`.

## Usage (PowerShell)
```powershell
python scripts\verify_repo.py
```
