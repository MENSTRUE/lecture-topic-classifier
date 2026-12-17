# Frontend AGENTS.md — Day 64: Lecture Topic Classifier Studio

## Scope
React 18 + TypeScript + Vite 3-column workbench (`ControlRail`, `ClassificationViewport`, `TelemetryRail`) connected exclusively to live FastAPI endpoints (`/api/*`).

## Rules
- Never hardcode mock prediction outputs; all classifications must come from `/api/classify` or `/api/classify/csv`.
- Build with `npm run build` before serving via FastAPI at `http://localhost:8000`.
