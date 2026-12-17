# Experiments & Champion Selection

## 1. Experimental Setup
- **Environment:** Kaggle `Tesla T4` GPU, Python `3.13.16`, PyTorch `2.11.0+cu130`, `seed = 42`.
- **Selection Criterion:** Highest **Validation Macro-F1** (tie-breaker: **Balanced Accuracy**) on `n = 1,298`.

## 2. Validation Set Comparison (`n = 1,298`)

| Model | Val Macro-F1 | Val Balanced Acc | Val Accuracy | Val Top-3 Acc |
|---|---:|---:|---:|---:|
| **`svd_mlp_pytorch` (Champion)** | **0.6652** | **0.7127** | **0.7227** | **0.9615** |
| `tfidf_logreg` | 0.6626 | 0.6631 | 0.7565 | 0.9684 |
| `tfidf_sgd_log` | 0.6296 | 0.6066 | 0.7334 | 0.9561 |
| `baseline_majority` | 0.0269 | 0.0833 | 0.1926 | 0.1926 |

## 3. Champion Selection Rationale
`svd_mlp_pytorch` won **Validation Macro-F1 (`0.6652`)** and achieved a clear lead in **Balanced Accuracy (`0.7127` vs `0.6631`)**, demonstrating stronger minority-class recall than linear TF-IDF baselines.
