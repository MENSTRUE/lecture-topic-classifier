# Frontend — Lecture Topic Classifier Studio (React + TypeScript + Vite)

## Technology Stack
- React 18, TypeScript (strict mode), Vite 6, `lucide-react`, custom dark workbench CSS (`src/styles/studio.css`).

## UI Architecture
3-column responsive workbench (`src/pages/DashboardPage.tsx`):
- `ControlRail.tsx`: Title/abstract input form, word counter, 5 one-click academic presets, `Min Confidence Guard` slider (`20%–85%`), `Top-K` selector (`3 / 5 / 12`), and batch CSV upload.
- `ClassificationViewport.tsx`: Primary topic hero card with `CONFIDENT` / `LOW CONFIDENCE` pill, Top-K recommendation cards, TF-IDF signal keyword chips, and 12-topic probability bar chart.
- `TelemetryRail.tsx`: CPU latency breakdown (`TF-IDF+SVD`, `ONNX`, `POST`), Held-Out Test KPIs, Validation Macro-F1 benchmark bars, and interactive Routing Log with CSV download/clear.

## Build & Dev Commands (PowerShell)
```powershell
Set-Location frontend
npm install
npm run build      # TypeScript check + production bundle -> frontend/dist/
npm run dev        # Optional dev server on :5173 proxying /api -> :8000
```
