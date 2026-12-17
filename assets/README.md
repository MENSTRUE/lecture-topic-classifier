# Assets — Visual Evidence, Screenshots & Diagrams

| Asset Path | Origin | Description |
|---|---|---|
| `assets/screenshots/Screenshot 2026-12-17 135343.png` | Live local browser capture (`http://localhost:8000`) | Verified **Lecture Topic Classifier Studio** UI (`ONNX READY`, `cs.CV 99.9%`, Top-3, TF-IDF keywords, 12-topic bars, `7.58 ms` latency, Routing Log) |
| `assets/plots/01_dataset_overview.png` | Kaggle notebook Cell 3 | Class distribution across 12 topics and document word-count histogram |
| `assets/plots/02_learning_curves.png` | Kaggle notebook Cell 4 | `svd_mlp_pytorch` 18-epoch training loss and 4-model Validation Macro-F1 comparison |
| `assets/plots/03_test_evaluation.png` | Kaggle notebook Cell 5 | Held-out test `12x12` confusion matrix and per-topic F1 bar chart (`n = 1,298`) |
| `assets/diagrams/inference_pipeline.mmd` | Kaggle notebook Cell 6 | Mermaid source diagram of the TF-IDF + SVD + ONNX CPU inference pipeline |
| `assets/examples/.gitkeep` | Repository scaffold | Placeholder; no separate example grid image was exported (error examples are recorded in `reports/test_errors_top.csv`) |
