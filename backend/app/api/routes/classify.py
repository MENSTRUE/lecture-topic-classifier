from __future__ import annotations

import csv
import io

from fastapi import APIRouter, File, Form, HTTPException, UploadFile
from fastapi.responses import PlainTextResponse

from app.inference.onnx_topic_classifier import get_classifier
from app.schemas.classification import (
    BatchClassifyRequest,
    BatchClassifyResponse,
    ClassifyRequest,
    ClassifyResponse,
)
from app.services.history_service import history_service

router = APIRouter(tags=["classification"])


@router.post("/classify", response_model=ClassifyResponse)
def classify_single(req: ClassifyRequest) -> ClassifyResponse:
    clf = get_classifier()
    pred = clf.predict(
        title=req.title,
        abstract=req.abstract,
        top_k=req.top_k,
        confidence_threshold=req.confidence_threshold,
    )
    entry = history_service.record(pred)
    return ClassifyResponse(**entry)


@router.post("/classify/batch", response_model=BatchClassifyResponse)
def classify_batch(req: BatchClassifyRequest) -> BatchClassifyResponse:
    clf = get_classifier()
    results = []
    for item in req.items:
        pred = clf.predict(
            title=item.title,
            abstract=item.abstract,
            top_k=item.top_k,
            confidence_threshold=item.confidence_threshold,
        )
        entry = history_service.record(pred)
        results.append(ClassifyResponse(**entry))
    return BatchClassifyResponse(count=len(results), results=results)


@router.post("/classify/csv", response_model=BatchClassifyResponse)
async def classify_csv_upload(
    file: UploadFile = File(...),
    top_k: int = Form(default=3),
    confidence_threshold: float = Form(default=0.40),
) -> BatchClassifyResponse:
    if not file.filename or not file.filename.lower().endswith(".csv"):
        raise HTTPException(status_code=400, detail="Please upload a valid .csv file.")

    raw = await file.read()
    if len(raw) > 2 * 1024 * 1024:
        raise HTTPException(status_code=413, detail="CSV file exceeds 2 MB limit.")

    try:
        decoded = raw.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise HTTPException(status_code=400, detail="CSV must be UTF-8 encoded.") from exc

    reader = csv.DictReader(io.StringIO(decoded))
    if not reader.fieldnames:
        raise HTTPException(status_code=400, detail="CSV header row is missing.")

    cols = {c.lower().strip(): c for c in reader.fieldnames}
    title_col = next((cols[k] for k in ("title", "titles", "headline") if k in cols), None)
    body_col = next((cols[k] for k in ("abstract", "abstracts", "summary", "summaries", "text", "content") if k in cols), None)
    if body_col is None and title_col is None:
        raise HTTPException(
            status_code=400,
            detail="CSV must include at least one text column (e.g., 'abstract', 'text', or 'title').",
        )

    clf = get_classifier()
    results = []
    for i, row in enumerate(reader):
        if i >= 50:
            break
        title = (row.get(title_col) or "").strip() if title_col else ""
        abstract = (row.get(body_col) or "").strip() if body_col else ""
        if len(f"{title} {abstract}".strip()) < 10:
            continue
        pred = clf.predict(
            title=title,
            abstract=abstract if abstract else title,
            top_k=max(1, min(12, top_k)),
            confidence_threshold=max(0.05, min(0.95, confidence_threshold)),
        )
        entry = history_service.record(pred)
        results.append(ClassifyResponse(**entry))

    if not results:
        raise HTTPException(status_code=400, detail="No valid rows (>=10 chars) found in uploaded CSV.")

    return BatchClassifyResponse(count=len(results), results=results)


@router.get("/history")
def list_history() -> dict[str, object]:
    items = history_service.list_items()
    return {"count": len(items), "items": items}


@router.delete("/history")
def clear_history() -> dict[str, str]:
    history_service.clear()
    return {"status": "cleared"}


@router.get("/history/csv", response_class=PlainTextResponse)
def download_history_csv() -> PlainTextResponse:
    csv_text = history_service.export_csv()
    return PlainTextResponse(
        content=csv_text,
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=day64_lecture_topic_routing.csv"},
    )
