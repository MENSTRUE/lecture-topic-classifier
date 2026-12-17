# Models — Model Registry & Inference Contract

## Artifact Registry

| File | Format | Architecture / Role | Key Verification |
|---|---|---|---|
| `lecture_topic_classifier.onnx` | ONNX Opset 17 | Champion `TopicMLP` (`192 -> 256 -> 128 -> 12`) for CPU inference | `passed = true`, `max_abs_diff = 2.98e-07`, `0.03 ms` median CPU |
| `text_featurizer.joblib` | Joblib (`dict`) | Train-only `TfidfVectorizer (15,000, 1–2 gram)` + `TruncatedSVD (192)` + `classes` | Required preprocessor before ONNX inference |
| `svd_mlp_pytorch.pt` | PyTorch `state_dict` | Source PyTorch weights for `TopicMLP` | Matches ONNX within `2.98e-07` |
| `tfidf_logreg.joblib` | Joblib (`LogisticRegression`) | Runner-up linear comparator (`Val Macro-F1 = 0.6626`) | Saved for reproducibility & comparison |
| `model_metadata.json` | JSON | Exact 12-class ordering, feature dims, and ONNX export report | Consumed by FastAPI `/api/metrics` |

## Preprocessing & Tensor Contract
1. Clean text: `re.sub(r"\s+", " ", f"{title}. {abstract}").strip()`.
2. Vectorize with `bundle["tfidf"].transform([text])` -> `bundle["svd"].transform(x_tfidf).astype(np.float32)`.
3. Run ONNX session with input name `svd_features` (`float32[batch, 192]`) -> output `logits` (`float32[batch, 12]`).
4. Apply softmax and map indices `0..11` to `["cs.AI", "cs.CL", "cs.CR", "cs.CV", "cs.HC", "cs.IR", "cs.LG", "cs.NE", "cs.RO", "cs.SE", "stat.ME", "stat.ML"]`.

## Checksum Verification (PowerShell)
```powershell
Get-FileHash models\lecture_topic_classifier.onnx, models\text_featurizer.joblib, models\svd_mlp_pytorch.pt, models\tfidf_logreg.joblib, models\model_metadata.json -Algorithm SHA256
```
Compare output hashes against `reports/artifact_manifest.json`.
