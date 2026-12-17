from __future__ import annotations

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_endpoint() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    body = res.json()
    assert body["status"] == "ok"
    assert body["model_ready"] is True
    assert body["num_classes"] == 12
    assert "cs.CV" in body["classes"]


def test_metrics_and_presets_endpoints() -> None:
    m = client.get("/api/metrics")
    assert m.status_code == 200
    m_data = m.json()
    assert m_data["test_metrics"]["champion_model"] == "svd_mlp_pytorch"
    assert len(m_data["validation_comparison"]) >= 4

    p = client.get("/api/presets")
    assert p.status_code == 200
    assert len(p.json()["presets"]) >= 5


def test_classify_single_abstract_returns_top3_and_keywords() -> None:
    payload = {
        "title": "Deep Convolutional Networks for Semantic Image Segmentation",
        "abstract": (
            "We propose a real-time convolutional neural network for pixel-level semantic segmentation "
            "and object detection in autonomous driving camera frames using multi-scale feature pyramids."
        ),
        "top_k": 3,
        "confidence_threshold": 0.30,
    }
    res = client.post("/api/classify", json=payload)
    assert res.status_code == 200
    data = res.json()
    assert data["primary_topic"]["code"] == "cs.CV"
    assert len(data["top_k"]) == 3
    assert len(data["all_probabilities"]) == 12
    assert len(data["top_keywords"]) >= 1
    assert data["latency"]["total_ms"] >= 0


def test_classify_low_confidence_threshold_guard() -> None:
    payload = {
        "title": "General interdisciplinary seminar",
        "abstract": "This short seminar discusses general research methods and open questions across computing.",
        "top_k": 3,
        "confidence_threshold": 0.95,
    }
    res = client.post("/api/classify", json=payload)
    assert res.status_code == 200
    assert res.json()["status"] == "low_confidence"


def test_batch_classify_and_history_csv_export() -> None:
    client.delete("/api/history")
    batch_payload = {
        "items": [
            {
                "title": "Quadrotor SLAM",
                "abstract": "Visual-inertial SLAM and trajectory optimization for autonomous mobile robot navigation.",
                "top_k": 3,
            },
            {
                "title": "Transformer Language Models",
                "abstract": "Pretrained multilingual transformer models for neural machine translation and question answering.",
                "top_k": 3,
            },
        ]
    }
    res = client.post("/api/classify/batch", json=batch_payload)
    assert res.status_code == 200
    assert res.json()["count"] == 2

    csv_res = client.get("/api/history/csv")
    assert csv_res.status_code == 200
    assert "primary_topic" in csv_res.text
    assert len(csv_res.text.strip().splitlines()) >= 3
