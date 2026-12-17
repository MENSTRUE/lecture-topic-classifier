# Model Card — Lecture Topic Classifier (`svd_mlp_pytorch` ONNX)

- **Identitas Model:** `TopicMLP` (`models/lecture_topic_classifier.onnx`, ONNX Opset 17) berpasangan dengan `models/text_featurizer.joblib` (`TF-IDF 15.000 + TruncatedSVD 192`).
- **Tujuan Penggunaan (*Intended Use*):** Membantu klasifikasi topik utama dan rekomendasi Top-3 untuk judul/abstrak makalah dan catatan kuliah berbahasa Inggris di lingkungan lokal.
- **Kontrak Input / Output:** Input teks -> `svd_features` (`float32[batch, 192]`) -> Output `logits` (`float32[batch, 12]`) -> *softmax* pada 12 kelas arXiv (`cs.AI` s.d. `stat.ML`).
- **Performa Held-Out Test (`n = 1.298`):** Macro-F1 `0,6184` (`95% CI: 0,5771–0,6590`), Top-3 Accuracy `0,9561`, Balanced Accuracy `0,6505`.
- **Paritas & Latensi ONNX:** `max_abs_diff = 2.98e-07`, latensi median ONNX CPU `0,03 ms` (`~7,58 ms` *end-to-end* di aplikasi lokal).
- **Bias & Keterbatasan:** Performa lebih rendah pada kelas ber-support kecil (`stat.ME`, `cs.SE`, `cs.HC`) dan teks di luar domain arXiv berbahasa Inggris.
- **Batasan Keamanan:** Bukan sistem penilaian akademik otomatis; hasil *low_confidence* harus ditinjau manual.
