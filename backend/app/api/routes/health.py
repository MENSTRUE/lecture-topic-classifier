from __future__ import annotations

from fastapi import APIRouter

from app.core.config import FEATURIZER_PATH, MODEL_PATH
from app.inference.onnx_topic_classifier import get_classifier
from app.schemas.classification import HealthResponse

router = APIRouter(tags=["health"])


@router.get("/health", response_model=HealthResponse)
def health_check() -> HealthResponse:
    clf = get_classifier()
    return HealthResponse(
        status="ok",
        model_ready=True,
        champion_model=clf.champion_model,
        num_classes=len(clf.classes),
        classes=clf.classes,
        onnx_file=MODEL_PATH.name,
        featurizer_file=FEATURIZER_PATH.name,
    )
