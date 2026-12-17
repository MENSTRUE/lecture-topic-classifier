# Arsitektur Sistem

## 1. Diagram Alur Inferensi
```mermaid
flowchart LR
    A[Input Judul & Abstrak Kuliah] --> B[FastAPI /api/classify]
    B --> C[text_featurizer.joblib: TF-IDF 15k + TruncatedSVD 192]
    C --> D[ONNX Runtime CPU: lecture_topic_classifier.onnx]
    D --> E[Softmax 12 Topik + Confidence Guard + Top TF-IDF Keywords]
    E --> F[React Studio Viewport & In-Memory CSV Log]
```

## 2. Komponen Utama
- **Backend (`backend/app/`):** FastAPI modular dengan `OnnxTopicClassifier`, `HistoryService` berbasis memori (tanpa simpan ke disk), dan `metrics_service` yang membaca langsung `reports/`.
- **Frontend (`frontend/src/`):** React 18 + TypeScript *3-column studio* (`ControlRail`, `ClassificationViewport`, `TelemetryRail`) yang dikompilasi ke `frontend/dist/` dan disajikan langsung oleh FastAPI.
