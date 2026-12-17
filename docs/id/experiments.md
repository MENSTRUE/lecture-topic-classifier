# Eksperimen & Logika Seleksi Champion

## 1. Konfigurasi Eksperimen
- **Lingkungan:** Kaggle GPU `Tesla T4`, Python `3.13.16`, PyTorch `2.11.0+cu130`, `seed = 42`.
- **Metrik Seleksi:** **Validation Macro-F1** (tie-breaker: **Balanced Accuracy**) pada `n = 1.298`.

## 2. Perbandingan Model di Validation Set (`n = 1.298`)

| Model | Val Macro-F1 | Val Balanced Acc | Val Accuracy | Val Top-3 Acc |
|---|---:|---:|---:|---:|
| **`svd_mlp_pytorch` (Champion)** | **0,6652** | **0,7127** | **0,7227** | **0,9615** |
| `tfidf_logreg` | 0,6626 | 0,6631 | 0,7565 | 0,9684 |
| `tfidf_sgd_log` | 0,6296 | 0,6066 | 0,7334 | 0,9561 |
| `baseline_majority` | 0,0269 | 0,0833 | 0,1926 | 0,1926 |

## 3. Alasan Pemilihan Champion
`svd_mlp_pytorch` dipilih secara otomatis berdasarkan **Validation Macro-F1 tertinggi (`0,6652`)** dan keunggulan signifikan pada **Balanced Accuracy (`0,7127` vs `0,6631`)**, menandakan kemampuan lebih baik dalam menangkap kelas minoritas dibandingkan model linear.
