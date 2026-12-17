from __future__ import annotations

import json
import sys
import warnings
from pathlib import Path

import joblib
import numpy as np
import onnxruntime as ort

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    required_dirs = ["notebooks", "models", "reports", "assets", "backend", "frontend", "docs", "scripts"]
    for d in required_dirs:
        assert (ROOT / d).is_dir(), f"Missing required directory: {d}"
    assert not (ROOT / "datasets").exists(), "Forbidden 'datasets/' directory found in repo!"

    test_metrics_path = ROOT / "reports" / "test_metrics.json"
    assert test_metrics_path.exists(), "Missing reports/test_metrics.json"
    tm = json.loads(test_metrics_path.read_text(encoding="utf-8"))

    featurizer_path = ROOT / "models" / "text_featurizer.joblib"
    onnx_path = ROOT / "models" / "lecture_topic_classifier.onnx"
    assert featurizer_path.exists(), f"Missing {featurizer_path}"
    assert onnx_path.exists(), f"Missing {onnx_path}"

    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        bundle = joblib.load(featurizer_path)

    x_tfidf = bundle["tfidf"].transform(["Convolutional neural networks for real-time object detection"])
    z_svd = bundle["svd"].transform(x_tfidf).astype(np.float32)

    sess = ort.InferenceSession(str(onnx_path), providers=["CPUExecutionProvider"])
    in_name = sess.get_inputs()[0].name
    logits = sess.run(None, {in_name: z_svd})[0]
    assert logits.shape == (1, len(bundle["classes"])), f"Unexpected output shape: {logits.shape}"

    pred_topic = bundle["classes"][int(np.argmax(logits[0]))]
    print(
        f"VERIFY PASS | Champion={tm.get('champion_model')} | "
        f"Test Macro-F1={tm['test_metrics']['macro_f1']:.4f} | "
        f"Top-3 Acc={tm['test_metrics']['top3_acc']:.4f} | "
        f"Dummy Inference={pred_topic} {logits.shape}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
