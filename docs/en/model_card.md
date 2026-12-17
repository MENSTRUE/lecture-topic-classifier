# Model Card — Lecture Topic Classifier (`svd_mlp_pytorch` ONNX)

- **Model Identity:** `TopicMLP` (`models/lecture_topic_classifier.onnx`, ONNX Opset 17) paired with `models/text_featurizer.joblib` (`TF-IDF 15,000 + TruncatedSVD 192`).
- **Intended Use:** Local CPU primary-topic classification and Top-3 topic recommendation for English academic titles and lecture abstracts.
- **Input / Output Contract:** Text -> `svd_features` (`float32[batch, 192]`) -> `logits` (`float32[batch, 12]`) -> softmax across 12 arXiv categories (`cs.AI` to `stat.ML`).
- **Held-Out Test Performance (`n = 1,298`):** Macro-F1 `0.6184` (`95% CI: 0.5771–0.6590`), Top-3 Accuracy `0.9561`, Balanced Accuracy `0.6505`.
- **ONNX Parity & Latency:** `max_abs_diff = 2.98e-07`, median ONNX CPU latency `0.03 ms` (`~7.58 ms` end-to-end in local studio).
- **Bias & Limitations:** Lower precision/F1 on minority classes (`stat.ME`, `cs.SE`, `cs.HC`) and out-of-domain non-English inputs.
- **Safety Restrictions:** Not for automated academic grading; `low_confidence` outputs require human review.
