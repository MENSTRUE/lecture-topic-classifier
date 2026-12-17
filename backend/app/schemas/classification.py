from __future__ import annotations

from typing import Literal
from pydantic import BaseModel, Field


class ClassifyRequest(BaseModel):
    title: str = Field(default="", max_length=500, description="Optional lecture or paper title")
    abstract: str = Field(..., min_length=10, max_length=15000, description="Lecture notes or abstract text")
    top_k: int = Field(default=3, ge=1, le=12)
    confidence_threshold: float = Field(default=0.40, ge=0.05, le=0.95)


class BatchClassifyRequest(BaseModel):
    items: list[ClassifyRequest] = Field(..., min_length=1, max_length=50)


class TopicPrediction(BaseModel):
    code: str
    name: str
    group: str
    description: str
    probability: float
    percentage: float


class KeywordSignal(BaseModel):
    term: str
    weight: float


class LatencyBreakdown(BaseModel):
    featurize_ms: float
    onnx_ms: float
    postprocess_ms: float
    total_ms: float


class ClassifyResponse(BaseModel):
    id: str
    timestamp: str
    title: str
    snippet: str
    word_count: int
    primary_topic: TopicPrediction
    confidence: float
    status: Literal["confident", "low_confidence"]
    confidence_threshold: float
    top_k: list[TopicPrediction]
    all_probabilities: list[TopicPrediction]
    top_keywords: list[KeywordSignal]
    latency: LatencyBreakdown


class BatchClassifyResponse(BaseModel):
    count: int
    results: list[ClassifyResponse]


class HealthResponse(BaseModel):
    status: Literal["ok", "degraded"]
    model_ready: bool
    champion_model: str
    num_classes: int
    classes: list[str]
    onnx_file: str
    featurizer_file: str
