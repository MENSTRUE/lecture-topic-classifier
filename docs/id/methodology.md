# Metodologi Penelitian & Rekayasa

## 1. Pembersihan Teks & Ekstraksi Label
- Judul dan abstrak digabung menjadi satu teks (`"{title}. {abstract}"`) dan dinormalisasi spasinya.
- Untuk sumber *multi-label* (`terms`), elemen pertama daftar kategori diekstrak sebagai *primary topic*.
- Deduplikasi MD5 pada teks *lowercase* dilakukan sebelum pemisahan data untuk mencegah kebocoran identik lintas split.

## 2. Feature Extraction (Train-Only Fit)
- **TF-IDF:** `TfidfVectorizer(max_features=15000, ngram_range=(1, 2), sublinear_tf=True, stop_words="english")` di-fit khusus pada `6.055` dokumen train.
- **Reduksi Dimensi:** `TruncatedSVD(n_components=192, random_state=42)` di-fit khusus pada matriks TF-IDF train untuk menghasilkan vektor padat `float32[batch, 192]`.

## 3. Arsitektur & Pelatihan Model
- **Champion (`svd_mlp_pytorch`):** `TopicMLP` (`192 -> 256 -> 128 -> 12`) dengan `BatchNorm1d`, `SiLU`, dan `Dropout(0.30 / 0.20)`.
- **Loss & Optimizer:** `CrossEntropyLoss` berbobot kelas (*inverse frequency*), `AdamW(lr=1.5e-3, weight_decay=1e-4)`, `batch_size=128`, `18` epoch di GPU Kaggle `Tesla T4`.
- **Pembanding:** `baseline_majority`, `tfidf_logreg` (`C=2.0`, balanced), dan `tfidf_sgd_log` (`alpha=1e-5`, balanced).
