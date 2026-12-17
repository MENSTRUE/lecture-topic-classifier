# System Architecture

## 1. Inference Data Flow
```mermaid
flowchart LR
    A[Lecture Title & Abstract Input] --> B[FastAPI /api/classify]
    B --> C[text_featurizer.joblib: TF-IDF 15k + TruncatedSVD 192]
    C --> D[ONNX Runtime CPU: lecture_topic_classifier.onnx]
    D --> E[12-Topic Softmax + Confidence Guard + Top TF-IDF Keywords]
    E --> F[React Studio Viewport & In-Memory CSV Log]
```

## 2. Components
- **Backend (`backend/app/`):** Modular FastAPI service with `OnnxTopicClassifier`, in-memory `HistoryService` (zero disk storage), and `metrics_service` reading `reports/`.
- **Frontend (`frontend/src/`):** React 18 + TypeScript 3-column workbench (`ControlRail`, `ClassificationViewport`, `TelemetryRail`) built to `frontend/dist/` and served by FastAPI.
