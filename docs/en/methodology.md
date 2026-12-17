# Research & Engineering Methodology

## 1. Text Cleaning & Primary Label Extraction
- Title and abstract are concatenated (`"{title}. {abstract}"`) and whitespace-normalized.
- For multi-label sources (`terms`), the first listed category is extracted as the primary topic.
- Exact MD5 deduplication on lowercased text runs strictly before splitting to prevent identical-text leakage.

## 2. Train-Only Feature Extraction
- **TF-IDF:** `TfidfVectorizer(max_features=15000, ngram_range=(1, 2), sublinear_tf=True, stop_words="english")` fit strictly on the `6,055` training documents.
- **Dimensionality Reduction:** `TruncatedSVD(n_components=192, random_state=42)` fit strictly on the training TF-IDF matrix to produce dense `float32[batch, 192]` features.

## 3. Model Architecture & Training
- **Champion (`svd_mlp_pytorch`):** `TopicMLP` (`192 -> 256 -> 128 -> 12`) with `BatchNorm1d`, `SiLU`, and `Dropout(0.30 / 0.20)`.
- **Loss & Optimizer:** Inverse-frequency class-weighted `CrossEntropyLoss`, `AdamW(lr=1.5e-3, weight_decay=1e-4)`, `batch_size=128`, `18` epochs on Kaggle `Tesla T4` GPU.
- **Comparators:** `baseline_majority`, `tfidf_logreg` (`C=2.0`, balanced), and `tfidf_sgd_log` (`alpha=1e-5`, balanced).
