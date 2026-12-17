from __future__ import annotations

import json
import re
import time
import warnings
from pathlib import Path
from typing import Any

import joblib
import numpy as np
import onnxruntime as ort

from app.core.config import FEATURIZER_PATH, METADATA_PATH, MODEL_PATH
from app.core.topics import describe_topic


def clean_academic_text(title: str, abstract: str) -> str:
    combined = f"{title.strip()}. {abstract.strip()}".strip(" .") if title.strip() else abstract.strip()
    return re.sub(r"\s+", " ", combined).strip()


def _softmax(logits: np.ndarray) -> np.ndarray:
    shifted = logits - np.max(logits, axis=1, keepdims=True)
    exps = np.exp(shifted)
    return exps / np.sum(exps, axis=1, keepdims=True)


class OnnxTopicClassifier:
    """Loads train-only TF-IDF + TruncatedSVD featurizer and ONNX CPU champion."""

    def __init__(
        self,
        model_path: Path = MODEL_PATH,
        featurizer_path: Path = FEATURIZER_PATH,
        metadata_path: Path = METADATA_PATH,
    ) -> None:
        self.model_path = Path(model_path)
        self.featurizer_path = Path(featurizer_path)
        self.metadata_path = Path(metadata_path)

        if not self.model_path.exists():
            raise FileNotFoundError(f"ONNX model not found: {self.model_path}")
        if not self.featurizer_path.exists():
            raise FileNotFoundError(f"Featurizer bundle not found: {self.featurizer_path}")

        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            bundle = joblib.load(self.featurizer_path)

        self.tfidf = bundle["tfidf"]
        self.svd = bundle["svd"]
        self.classes: list[str] = list(bundle["classes"])
        self.feature_names: np.ndarray = self.tfidf.get_feature_names_out()

        self.metadata: dict[str, Any] = {}
        if self.metadata_path.exists():
            self.metadata = json.loads(self.metadata_path.read_text(encoding="utf-8"))

        self.champion_model: str = str(self.metadata.get("champion_model", "svd_mlp_pytorch"))
        self.session = ort.InferenceSession(str(self.model_path), providers=["CPUExecutionProvider"])
        self.input_name: str = self.session.get_inputs()[0].name

    def _extract_top_keywords(self, tfidf_row, limit: int = 8) -> list[dict[str, Any]]:
        coo = tfidf_row.tocoo()
        if coo.nnz == 0:
            return []
        order = np.argsort(coo.data)[::-1][:limit]
        keywords = []
        for idx in order:
            term = str(self.feature_names[coo.col[idx]])
            weight = round(float(coo.data[idx]), 4)
            keywords.append({"term": term, "weight": weight})
        return keywords

    def predict(
        self,
        title: str,
        abstract: str,
        top_k: int = 3,
        confidence_threshold: float = 0.40,
    ) -> dict[str, Any]:
        t_start = time.perf_counter()
        cleaned = clean_academic_text(title, abstract)
        word_count = len(cleaned.split())

        t0 = time.perf_counter()
        x_tfidf = self.tfidf.transform([cleaned])
        z_svd = self.svd.transform(x_tfidf).astype(np.float32)
        featurize_ms = (time.perf_counter() - t0) * 1000.0

        t1 = time.perf_counter()
        raw_out = self.session.run(None, {self.input_name: z_svd})[0]
        onnx_ms = (time.perf_counter() - t1) * 1000.0

        t2 = time.perf_counter()
        probs = _softmax(np.asarray(raw_out, dtype=np.float32))[0]
        ranked_indices = np.argsort(probs)[::-1]

        ranked_topics = []
        for idx in ranked_indices:
            code = self.classes[int(idx)]
            prob = float(probs[int(idx)])
            info = describe_topic(code)
            ranked_topics.append(
                {
                    "code": info["code"],
                    "name": info["name"],
                    "group": info["group"],
                    "description": info["description"],
                    "probability": round(prob, 6),
                    "percentage": round(prob * 100.0, 2),
                }
            )

        primary = ranked_topics[0]
        confidence = float(primary["probability"])
        status = "confident" if confidence >= confidence_threshold else "low_confidence"
        top_keywords = self._extract_top_keywords(x_tfidf, limit=8)
        postprocess_ms = (time.perf_counter() - t2) * 1000.0
        total_ms = (time.perf_counter() - t_start) * 1000.0

        return {
            "title": title.strip() or "(Untitled Lecture Note)",
            "snippet": cleaned[:220] + ("..." if len(cleaned) > 220 else ""),
            "word_count": word_count,
            "primary_topic": primary,
            "confidence": round(confidence, 6),
            "status": status,
            "confidence_threshold": round(confidence_threshold, 4),
            "top_k": ranked_topics[: max(1, min(top_k, len(ranked_topics)))],
            "all_probabilities": ranked_topics,
            "top_keywords": top_keywords,
            "latency": {
                "featurize_ms": round(featurize_ms, 3),
                "onnx_ms": round(onnx_ms, 3),
                "postprocess_ms": round(postprocess_ms, 3),
                "total_ms": round(total_ms, 3),
            },
        }


_classifier_singleton: OnnxTopicClassifier | None = None


def get_classifier() -> OnnxTopicClassifier:
    global _classifier_singleton
    if _classifier_singleton is None:
        _classifier_singleton = OnnxTopicClassifier()
    return _classifier_singleton
