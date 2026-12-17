# Day 64 — Lecture Topic Classifier: Academic & Lecture Abstract Topic Routing

[![Series](https://img.shields.io/badge/100%20Days%20of%20Projects-Day%2064-10b981)](#1-project-title-dan-identitas-proyek)
[![Model](https://img.shields.io/badge/Champion-SVD%20%2B%20PyTorch%20MLP%20(ONNX%20Opset%2017)-0ea5e9)](#20-model-architecture)
[![Test Macro-F1](https://img.shields.io/badge/Held--Out%20Macro--F1-0.6184-f59e0b)](#25-final-held-out-test-metrics)
[![Top-3 Acc](https://img.shields.io/badge/Test%20Top--3%20Acc-95.61%25-10b981)](#25-final-held-out-test-metrics)
[![ONNX CPU](https://img.shields.io/badge/ONNX%20CPU-0.03%20ms-6366f1)](#28-model-artifacts-dan-inference-contracts)
[![Docs](https://img.shields.io/badge/Docs-Bahasa%20Indonesia%20%7C%20English-8b5cf6)](#45-references-dan-additional-documentation)

> **Navigasi Dokumentasi Lengkap:** [Dokumentasi Bahasa Indonesia (`docs/id/README.md`)](docs/id/README.md) · [English Documentation (`docs/en/README.md`)](docs/en/README.md) · [Panduan Coding Agent (`AGENTS.md`)](AGENTS.md)

## Live Application Preview — Lecture Topic Classifier Studio

![Lecture Topic Classifier Studio Live Screenshot](assets/screenshots/Screenshot%202026-12-17%20135343.png)

*Gambar 0 (`assets/screenshots/Screenshot 2026-12-17 135343.png`): Tangkapan layar aplikasi **Lecture Topic Classifier Studio** berjalan lokal di `http://localhost:8000` (`ONNX READY`) — menampilkan prediksi `cs.CV (Computer Vision & Pattern Recognition)` sebesar `99.9%` (`CONFIDENT`), rekomendasi **Top-3 Topics**, chip **Top TF-IDF Signal Terms**, distribusi softmax seluruh 12 topik, rincian latensi CPU (`7.58 ms` total; `0.15 ms` ONNX), benchmark **Validation Macro-F1**, dan **Routing Log** dengan ekspor CSV.*

---

## 1. Project Title dan Identitas Proyek

- **Nama Proyek:** Lecture Topic Classifier Studio — Academic & Lecture Abstract Topic Routing
- **Seri:** 100 Days of Projects (Day 64)
- **Repository GitHub:** `https://github.com/MENSTRUE/lecture-topic-classifier.git`
- **Tugas Utama:** Klasifikasi topik utama dan rekomendasi **Top-3 topik** dari judul serta abstrak/catatan kuliah berbahasa Inggris lintas **12 kategori arXiv** (`cs.AI`, `cs.CL`, `cs.CR`, `cs.CV`, `cs.HC`, `cs.IR`, `cs.LG`, `cs.NE`, `cs.RO`, `cs.SE`, `stat.ME`, `stat.ML`) secara lokal di CPU tanpa API eksternal.
- **Artefak Inferensi Utama:** `models/text_featurizer.joblib` (`TfidfVectorizer` 15.000 fitur + `TruncatedSVD` 192 komponen, *fit train-only*) + `models/lecture_topic_classifier.onnx` (`svd_mlp_pytorch`, ONNX Opset 17, `max_abs_diff = 2.98e-07`, latensi median ONNX CPU `0,03 ms`).

## 2. Professional Overview

**Lecture Topic Classifier Studio** adalah proyek *natural language processing (NLP)* dan aplikasi web *full-stack* yang mengaudit dua sumber korpus makalah akademik arXiv (`arxiv_abstracts_multilabel` dan `arxiv_aiml_7700`), membuang **66.702 duplikat eksak (MD5)** sebelum pemisahan data, membandingkan 4 kandidat model (`baseline_majority`, `tfidf_logreg`, `tfidf_sgd_log`, dan `svd_mlp_pytorch`), mengekspor champion `svd_mlp_pytorch` ke **ONNX Runtime CPU**, serta menyajikannya melalui **FastAPI** dan **React + TypeScript** lengkap dengan *explainability* kata kunci TF-IDF, *confidence guard*, *batch CSV routing*, dan ekspor riwayat CSV tanpa menyimpan teks ke disk.

## 3. Executive Summary

- **Masalah:** Mahasiswa, dosen, dan pengelola LMS sering kewalahan menandai dan mengelompokkan ratusan catatan kuliah, silabus, serta abstrak makalah ke dalam kategori bidang ilmu yang konsisten.
- **Solusi:** Pipeline klasifikasi teks lokal berbasis `TF-IDF + TruncatedSVD + PyTorch MLP -> ONNX CPU` dengan UI 3-kolom, 5 preset akademik, unggah batch CSV (hingga 50 baris), *Min Confidence Guard*, dan ekspor CSV (*zero disk retention*).
- **Hasil Kunci Held-Out Test (`n = 1.298`):**
  - **Test Macro-F1 (Primary):** **`0,6184`** (*95% Bootstrap CI:* `0,5771 – 0,6590`).
  - **Test Top-3 Accuracy:** **`0,9561` (`95,61%`)** — topik benar hampir selalu masuk 3 rekomendasi teratas.
  - **Test Balanced Accuracy:** **`0,6505`**.
  - **Validasi ONNX:** `passed = True`, paritas numerik `max_abs_diff = 2.98e-07` (`< 1e-4`), latensi median ONNX CPU **`0,03 ms`** (`~7,58 ms` *end-to-end* termasuk TF-IDF + SVD saat uji aplikasi lokal).
- **Kejujuran Ilmiah:** Performa kuat pada topik mayoritas/spesifik seperti `cs.RO` (`F1 = 0,8969`), `cs.CV` (`0,8532`), dan `cs.NE` (`0,8267`), namun lebih lemah pada kelas minoritas atau lintas-disiplin seperti `stat.ME` (`0,3000`, support 12), `cs.SE` (`0,3529`, support 14), `cs.HC` (`0,4000`, support 9), dan `cs.AI` (`0,4423`).

## 4. Real-World Problem Statement

Koleksi catatan kuliah, transkrip ringkas, dan makalah referensi di lingkungan akademik terus bertambah setiap semester. Pengelompokan manual memakan waktu dan sering tidak konsisten, sedangkan pengiriman dokumen ke API LLM eksternal menimbulkan biaya serta kekhawatiran privasi. Proyek ini menyediakan mesin *topic routing* berbasis CPU lokal yang transparan, cepat, dan mudah diaudit.

## 5. Target Users dan Use Cases

- **Mahasiswa & Peneliti:** Mengelompokkan abstrak makalah referensi atau ringkasan kuliah secara instan sekaligus melihat 3 kategori paling relevan (*Top-3 routing*).
- **Dosen & Pengelola LMS:** Melakukan *tagging* massal daftar materi kuliah berbahasa Inggris melalui fitur unggah **Batch CSV** dan mengunduh hasilnya ke CSV.
- **ML & Full-Stack Engineer:** Mempelajari praktik *zero-leakage* (deduplikasi MD5 lintas sumber sebelum split + *fit featurizer* khusus *train*), pemilihan model jujur di validasi, serta paritas PyTorch-ke-ONNX.

## 6. Objectives dan Research Questions

1. **RQ1 (Linear TF-IDF vs SVD + Neural MLP):** Apakah `svd_mlp_pytorch` (`TF-IDF 15.000 -> TruncatedSVD 192 -> MLP`) mampu mengungguli `tfidf_logreg`, `tfidf_sgd_log`, dan `baseline_majority` pada **Validation Macro-F1**?
2. **RQ2 (Dampak Deduplikasi Multi-Sumber):** Seberapa besar potensi kebocoran data (*data leakage*) akibat tumpang tindih antara `arxiv_data.csv`, `arxiv_data_210930-054931.csv`, dan `arxiv_ai_ml_papers.csv`?
3. **RQ3 (Kegunaan Top-3 Routing):** Pada tugas multi-label alami seperti makalah arXiv yang dipetakan ke 1 topik utama, seberapa tinggi **Top-3 Accuracy** pada *held-out test set*?

## 7. Scope dan Non-Goals

- **Dalam Cakupan (*In-Scope*):**
  - Klasifikasi topik utama dan rekomendasi Top-3/Top-5/All-12 untuk teks judul & abstrak akademik berbahasa Inggris.
  - Ekstraksi *Top TF-IDF Signal Terms* dari kosakata *train* untuk transparansi fitur, *Min Confidence Guard*, *batch CSV routing*, dan ekspor log CSV.
- **Di Luar Cakupan (*Non-Goals*):**
  - Transkripsi audio kuliah (ASR) atau peringkasan teks generatif (*abstractive summarization*).
  - Klasifikasi teks kuliah berbahasa Indonesia tanpa *fine-tuning* korpus lokal.
  - Integrasi langsung ke LMS kampus (Moodle/Canvas) atau *multi-tenant authentication*.

## 8. Before–Now–Next

- **Before (Baseline Awal):** `baseline_majority` hanya meraih `Val Macro-F1 = 0,0269` (`Balanced Acc = 0,0833`, `Top-3 Acc = 0,1926`), sedangkan korpus gabungan mentah memiliki **66.702 duplikat eksak MD5**.
- **Now (Implementasi Terverifikasi):** Korpus bersih `8.651` dokumen unik lintas 12 topik dilatih bebas kebocoran; `svd_mlp_pytorch` terpilih di validasi (`Val Macro-F1 = 0,6652`) dan mencapai `Test Macro-F1 = 0,6184` dengan **`Top-3 Accuracy = 0,9561`** (`n = 1.298`). Model diekspor ke `models/lecture_topic_classifier.onnx` (`diff = 2.98e-07`, `0,03 ms` CPU), lulus `verify_repo.py` (`VERIFY PASS`), lulus `5/5` uji `pytest`, build React bersih (`1.30s`), dan berjalan penuh di `http://localhost:8000`.
- **Next (Prioritas Pengembangan Berikutnya):** Menangani ketidakseimbangan kelas minoritas (`stat.ME`, `cs.HC`, `cs.SE`), mendukung klasifikasi *multi-label* sejati (`BCEWithLogitsLoss`), serta mengevaluasi *transformer* ringan atau korpus bilingual Indonesia–Inggris.

## 9. Current Implementation Status

| Komponen | Status | Bukti Terverifikasi |
|---|---|---|
| Pipeline Eksperimen Kaggle | **Implemented & Verified** | `notebooks/day64_lecture_topic_classifier.ipynb`, `reports/test_metrics.json`, `reports/artifact_manifest.json` |
| Featurizer & Model ONNX Champion | **Implemented & Verified** | `models/text_featurizer.joblib`, `models/lecture_topic_classifier.onnx` (`passed: true`, `diff: 2.98e-07`, `0,03 ms` CPU) |
| Backend FastAPI Modular + API Tests | **Implemented & Verified** | `backend/app/main.py`, `backend/tests/test_api.py` (`5 passed in 1.96s`) |
| Script Verifikasi Repository | **Implemented & Verified** | `scripts/verify_repo.py` (`VERIFY PASS`, dummy inference `cs.CV (1, 12)`) |
| Frontend Lecture Topic Classifier Studio | **Implemented & Verified** | `frontend/src/pages/DashboardPage.tsx`, `npm run build` (`1.30s`), teruji live di browser (`ONNX READY`) |
| Screenshot Live Aplikasi | **Implemented & Verified** | `assets/screenshots/Screenshot 2026-12-17 135343.png` (disematkan di atas README ini) |
| Dokumentasi Bilingual (`docs/id` & `docs/en`) | **Implemented & Verified** | `README.md` (45 bagian), `AGENTS.md`, README komponen, serta `docs/id/` & `docs/en/` |
| Multi-Label Native & Dukungan Bahasa Indonesia | **Planned (Belum Diimplementasikan)** | Tercatat pada Bagian 39–41 (*Limitations & Roadmap*) |

## 10. Key Features dan Feature Maturity

- **Single Lecture / Paper Routing (`Verified`):** Input judul (opsional) dan abstrak/catatan kuliah dengan validasi panjang minimal 10 karakter, penghitung jumlah kata, dan klasifikasi langsung via `POST /api/classify`.
- **Quick Academic Presets (`Verified`):** 5 contoh abstrak akademik lintas topik (`cs.CV`, `cs.CL`, `cs.RO`, `cs.IR`, `cs.CR`) dari `GET /api/presets` untuk pengujian 1 klik.
- **Explainability & Confidence Guard (`Verified`):** Menampilkan **Top TF-IDF Signal Terms** beserta bobotnya, slider **Min Confidence Guard** (`20%–85%`) yang menandai status `CONFIDENT` vs `LOW CONFIDENCE · REVIEW`, serta pemilihan `Top 3 / Top 5 / All 12`.
- **Batch CSV Routing & History CSV Export (`Verified`):** Unggah file `.csv` berisi kolom `title` dan/atau `abstract` (hingga 50 baris, maksimal 2 MB) via `POST /api/classify/csv`, dan unduh seluruh log sesi anonim lewat `GET /api/history/csv`.
- **Live Telemetry & Benchmark Rail (`Verified`):** Menampilkan rincian latensi CPU (`TF-IDF+SVD`, `ONNX`, `POST`), skor *Held-Out Test* (`0.6184` Macro-F1, `95.6%` Top-3 Acc), dan perbandingan *Validation Macro-F1*.

## 11. System Architecture

```mermaid
flowchart LR
    subgraph Client["Frontend (Lecture Topic Classifier Studio — React + TS)"]
        CR["ControlRail: Input Form, 5 Presets, Confidence Guard, CSV Upload"]
        CV["ClassificationViewport: Primary Card, Top-K, TF-IDF Keywords, 12-Topic Bars"]
        TR["TelemetryRail: CPU Latency Breakdown, Benchmarks, Routing Log + CSV"]
    end

    subgraph Server["Backend (FastAPI Modular Service)"]
        API["REST API (/api/classify, /api/classify/batch, /api/classify/csv, /api/metrics, /api/history*)"]
        FE["text_featurizer.joblib (Train-Only TF-IDF 15k + TruncatedSVD 192)"]
        ORT["ONNX Runtime CPU (models/lecture_topic_classifier.onnx — Opset 17)"]
        HS["In-Memory HistoryService (Zero Disk Retention + CSV Export)"]
    end

    CR -->|JSON / CSV Multipart| API
    API --> FE --> ORT --> HS
    HS -->|Top-K + All 12 Probs + Keywords + Latency| CV
    HS --> TR
```

## 12. End-to-End Workflow

1. **Audit 2 Sumber Dataset (3 File CSV):** Memindai `arxiv_data.csv` (`51.774` baris), `arxiv_data_210930-054931.csv` (`56.181` baris), dan `arxiv_ai_ml_papers.csv` (`7.701` baris).
2. **Ekstraksi Topik Utama & Deduplikasi MD5:** Menggabungkan judul + abstrak, mengambil topik pertama (*primary topic*), menyaring teks `< 30` karakter, dan membuang **66.702 duplikat MD5** sebelum *split*.
3. **Seleksi Top-12 & Stratified Split (`70/15/15`):** Memilih 12 topik terpopuler dengan batas `min_class_samples = 30` dan batas sampel per kelas (`max_total_rows = 20.000`) -> **`8.651` dokumen bersih unik**, lalu dibagi berstrata (`seed = 42`) menjadi **Train `6.055` | Val `1.298` | Test `1.298`**.
4. **Train-Only Fit & Benchmark 4 Model:** Melatih `TfidfVectorizer` (`15.000` fitur, 1–2 gram) dan `TruncatedSVD` (`192` komponen) khusus pada *train set*, lalu membandingkan 4 model di validasi.
5. **Held-Out Test, ONNX Export & Studio Serving:** Mengevaluasi champion `svd_mlp_pytorch` sekali pada *test set*, mengekspor ke ONNX Opset 17, memverifikasi paritas (`diff = 2.98e-07`), dan melayaninya via FastAPI + React.

## 13. Dataset Sources dan Provenance

Proyek ini menggunakan **dua dataset publik arXiv asli dari Kaggle** yang digabungkan ke dalam bundel input notebook `wafabila/day-64-dataset`:

| Folder di Bundel Notebook | File & Jumlah Baris Mentah | Dataset Hulu Asli (Terverifikasi) | Kolom Terdeteksi |
|---|---|---|---|
| `arxiv_abstracts_multilabel` | `arxiv_data.csv` (`51.774` baris) & `arxiv_data_210930-054931.csv` (`56.181` baris) | [**arXiv Paper Abstracts** — `spsayakpaul/arxiv-paper-abstracts` (Kaggle)](https://www.kaggle.com/datasets/spsayakpaul/arxiv-paper-abstracts) | `titles` + `summaries`/`abstracts` -> `terms` |
| `arxiv_aiml_7700` | `arxiv_ai_ml_papers.csv` (`7.701` baris) | [**7700+ Latest ArXiv AI/ML Research Papers 2025–2026** — `shree0910/arxiv-aiml-research-papers-20252026` (Kaggle)](https://www.kaggle.com/datasets/shree0910/arxiv-aiml-research-papers-20252026) | `title` + `abstract` -> `primary_category` |
| **Bundel Input Kaggle Notebook** | `/kaggle/input/datasets/wafabila/day-64-dataset/day64_lecture_topic_classifier` | `wafabila/day-64-dataset` (gabungan kedua sumber di atas) | `3` file CSV (`115.656` baris mentah gabungan) |

- **Penyimpanan Lokal:** Folder `datasets/` **tidak disertakan** di repository Git (diblokir di `.gitignore`). Lihat [docs/id/dataset_provenance.md](docs/id/dataset_provenance.md) untuk cara memperoleh kembali kedua dataset asli tersebut.

## 14. Dataset Licensing dan Attribution

- **Status Lisensi Dataset Hulu:** Metadata makalah arXiv umumnya tersedia untuk riset publik (sering dirilis di bawah lisensi CC0/domain publik di Kaggle), namun teks lisensi eksak dari kedua halaman Kaggle (`spsayakpaul/arxiv-paper-abstracts` dan `shree0910/arxiv-aiml-research-papers-20252026`) **belum dicatat secara formal** di berkas audit JSON lokal (`reports/dataset_audit.json`). Pengguna wajib memverifikasi halaman lisensi resmi pada kedua tautan Kaggle di atas sebelum penggunaan komersial.
- **Kode Proyek ini:** Dilisensikan di bawah **MIT License** ([LICENSE](LICENSE)).

## 15. Dataset Discovery dan Audit

Berdasarkan `reports/dataset_audit.json` dan `reports/auxiliary_sources_audit.json`:
- **Total Baris Mentah Terbaca:** `115.656` baris dari 3 file CSV (`51.774 + 56.181 + 7.701`).
- **Duplikat Eksak MD5 Dibuang:** **`66.702` dokumen** (mayoritas akibat irisan antara `arxiv_data.csv` dan `arxiv_data_210930-054931.csv`).
- **Korpus Bersih Unik Digunakan:** **`8.651` dokumen** lintas **12 topik** setelah penyaringan Top-12 dan *downsampling* berimbang per kelas (`per_cls <= 1.666`).

![Dataset Overview](assets/plots/01_dataset_overview.png)

*Gambar 1 (`assets/plots/01_dataset_overview.png`): Distribusi jumlah dokumen pada 12 topik akademik terpopuler (kiri) dan histogram distribusi panjang teks dalam jumlah kata (kanan).*

## 16. Label / Class Definitions

Model memprediksi **12 kategori utama arXiv** (urutan abjad sesuai `models/model_metadata.json`):

| Indeks | Kode Topik | Bidang Ilmu | Jumlah Dokumen Bersih |
|---:|---|---|---:|
| 0 | `cs.AI` | Artificial Intelligence | 555 |
| 1 | `cs.CL` | Computation & Language (NLP) | 1.119 |
| 2 | `cs.CR` | Cryptography & Security | 149 |
| 3 | `cs.CV` | Computer Vision & Pattern Recognition | 1.666 |
| 4 | `cs.HC` | Human-Computer Interaction | 59 |
| 5 | `cs.IR` | Information Retrieval | 456 |
| 6 | `cs.LG` | Machine Learning | 1.666 |
| 7 | `cs.NE` | Neural & Evolutionary Computing | 511 |
| 8 | `cs.RO` | Robotics | 633 |
| 9 | `cs.SE` | Software Engineering | 93 |
| 10 | `stat.ME` | Methodology (Statistics) | 78 |
| 11 | `stat.ML` | Machine Learning (Statistics) | 1.666 |

Pada lapisan aplikasi (`backend/app/inference/onnx_topic_classifier.py`), tersedia status guardrail **`confident`** vs **`low_confidence`** berdasarkan ambang `confidence_threshold` (default `0.40`).

## 17. Data Cleaning dan Preprocessing

1. **Penggabungan & Pembersihan Teks:** Menggabungkan kolom judul dan abstrak (`"{title}. {abstract}"`), lalu menormalkan spasi berlebih (`re.sub(r"\s+", " ", s).strip()`). Teks dengan panjang `< 30` karakter dibuang pada tahap pelatihan.
2. **Ekstraksi Topik Utama:** Pada sumber *multi-label* (`terms`), kategori pertama dalam daftar diekstrak sebagai *primary topic*.
3. **Ekstraksi Fitur (*Train-Only Fit*):**
   - `TfidfVectorizer(max_features=15000, ngram_range=(1, 2), sublinear_tf=True, stop_words="english")`
   - `TruncatedSVD(n_components=192, random_state=42)` menghasilkan vektor padat `float32[batch, 192]`.

## 18. Dataset Split dan Sample Distribution

Pembagian berstrata (`70/15/15`, `seed = 42`, `reports/split_summary.csv`):

| Split | `cs.AI` | `cs.CL` | `cs.CR` | `cs.CV` | `cs.HC` | `cs.IR` | `cs.LG` | `cs.NE` | `cs.RO` | `cs.SE` | `stat.ME` | `stat.ML` | **Total** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Train (70%)** | 389 | 783 | 105 | 1.166 | 41 | 320 | 1.166 | 357 | 443 | 65 | 54 | 1.166 | **6.055** |
| **Val (15%)** | 83 | 168 | 22 | 250 | 9 | 68 | 250 | 77 | 95 | 14 | 12 | 250 | **1.298** |
| **Test (15%)** | 83 | 168 | 22 | 250 | 9 | 68 | 250 | 77 | 95 | 14 | 12 | 250 | **1.298** |
| **Total** | **555** | **1.119** | **149** | **1.666** | **59** | **456** | **1.666** | **511** | **633** | **93** | **78** | **1.666** | **8.651** |

## 19. Duplicate / Leakage Assessment

Berdasarkan `reports/leakage_audit.json`:
- **Deduplikasi MD5 Sebelum Split:** `true` — **66.702 duplikat eksak** dibuang sebelum *train/val/test split*, mencegah teks identik dari dua file CSV `arxiv_abstracts_multilabel` bocor ke *validation* atau *test*.
- **Zero-Leakage Featurization:** `TfidfVectorizer` dan `TruncatedSVD` di-`fit` **hanya pada 6.055 dokumen train**.
- **Split Disjointness:** Indeks `train`, `val`, dan `test` terverifikasi saling lepas (*disjoint*).
- **Keterbatasan Kebocoran:** Deduplikasi berbasis MD5 eksak tidak mendeteksi *near-duplicates* (misalnya revisi v1 vs v2 abstrak arXiv yang sedikit diubah redaksinya).

## 20. Model Architecture

- **Champion (`svd_mlp_pytorch` — `TopicMLP`):** Menerima vektor SVD `float32[batch, 192]`, diteruskan ke `Linear(192, 256) -> BatchNorm1d -> SiLU -> Dropout(0.30) -> Linear(256, 128) -> BatchNorm1d -> SiLU -> Dropout(0.20) -> Linear(128, 12)`.
- **Pembanding Linear 1 (`tfidf_logreg`):** `LogisticRegression(C=2.0, max_iter=1000, class_weight="balanced")` di atas matriks sparse TF-IDF `15.000` fitur.
- **Pembanding Linear 2 (`tfidf_sgd_log`):** `SGDClassifier(loss="log_loss", alpha=1e-5, class_weight="balanced")`.
- **Baseline (`baseline_majority`):** Selalu memprediksi kelas mayoritas *train set*.

## 21. Experiment Design dan Baseline

Seluruh 4 model dievaluasi pada *validation set* (`n = 1.298`) dengan **Validation Macro-F1** sebagai metrik seleksi utama (tie-breaker: **Balanced Accuracy**) karena distribusi kelas tidak seimbang (`59` hingga `1.666` dokumen). **Top-3 Accuracy** dilaporkan sebagai metrik kegunaan *topic recommendation*.

## 22. Training Configuration

Berdasarkan `reports/experiment_config.json` (Kaggle `Tesla T4`, Python `3.13.16`, PyTorch `2.11.0+cu130`):
- **Seed:** `42` · **TF-IDF Max Features:** `15.000` · **SVD Components:** `192`
- **MLP Hyperparameters:** `epochs = 18`, `batch_size = 128`, `AdamW(lr = 1.5e-3, weight_decay = 1e-4)`, dan `CrossEntropyLoss` dengan bobot invers proporsional frekuensi kelas *train*.

## 23. Champion Model Selection Logic

Dipilih murni berdasarkan **Validation Macro-F1 tertinggi** (`reports/validation_selection.json`): `svd_mlp_pytorch` meraih **`0,6652`** (unggul tipis atas `tfidf_logreg` `0,6626` dan unggul jauh pada *Balanced Accuracy*: `0,7127` vs `0,6631`).

## 24. Validation Metrics

Dari `reports/validation_comparison.csv` (`n = 1.298`):

| Model | Trainable | Val Macro-F1 | Val Balanced Acc | Val Accuracy | Val Top-3 Acc |
|---|---:|---:|---:|---:|---:|
| **`svd_mlp_pytorch` (Champion)** | **Ya** | **0,6652** | **0,7127** | **0,7227** | **0,9615** |
| `tfidf_logreg` | Ya | 0,6626 | 0,6631 | 0,7565 | 0,9684 |
| `tfidf_sgd_log` | Ya | 0,6296 | 0,6066 | 0,7334 | 0,9561 |
| `baseline_majority` | Tidak | 0,0269 | 0,0833 | 0,1926 | 0,1926 |

![Learning Curves & Validation Comparison](assets/plots/02_learning_curves.png)

*Gambar 2 (`assets/plots/02_learning_curves.png`): Penurunan training cross-entropy loss `svd_mlp_pytorch` selama 18 epoch (kiri) dan perbandingan Validation Macro-F1 keempat kandidat model (kanan).*

## 25. Final Held-Out Test Metrics

Evaluasi akhir dilakukan **satu kali** pada *held-out test set* (`n = 1.298`) menggunakan champion `svd_mlp_pytorch` (`reports/test_metrics.json`):

| Metrik Held-Out Test | Nilai | Catatan / Interval Kepercayaan |
|---|---:|---|
| **Test Macro-F1 (Primary)** | **`0,6184`** | **95% Bootstrap CI (500 resamples): `0,5771 – 0,6590`** |
| **Test Top-3 Accuracy** | **`0,9561`** | Topik benar masuk Top-3 pada **95,61%** dokumen test |
| **Test Balanced Accuracy** | **`0,6505`** | Rata-rata recall seimbang lintas 12 topik |

![Held-Out Test Evaluation](assets/plots/03_test_evaluation.png)

*Gambar 3 (`assets/plots/03_test_evaluation.png`): Confusion matrix 12x12 pada held-out test set (kiri) dan skor F1 per topik untuk champion `svd_mlp_pytorch` (kanan).*

## 26. Per-Class Metrics dan Confusion Matrix

Berdasarkan `reports/test_per_class_metrics.csv` (`n = 1.298`):

| Topik | Precision | Recall | F1-Score | Support |
|---|---:|---:|---:|---:|
| `cs.RO` | 0,8788 | 0,9158 | **0,8969** | 95 |
| `cs.CV` | 0,8352 | 0,8720 | **0,8532** | 250 |
| `cs.NE` | 0,8493 | 0,8052 | **0,8267** | 77 |
| `cs.IR` | 0,8226 | 0,7500 | **0,7846** | 68 |
| `cs.CL` | 0,7639 | 0,6548 | **0,7051** | 168 |
| `stat.ML` | 0,7112 | 0,6600 | **0,6846** | 250 |
| `cs.LG` | 0,6468 | 0,5640 | **0,6026** | 250 |
| `cs.CR` | 0,6000 | 0,5455 | **0,5714** | 22 |
| `cs.AI` | 0,3680 | 0,5542 | **0,4423** | 83 |
| `cs.HC` | 0,3125 | 0,5556 | **0,4000** | 9 |
| `cs.SE` | 0,3000 | 0,4286 | **0,3529** | 14 |
| `stat.ME` | 0,2143 | 0,5000 | **0,3000** | 12 |

Matriks konfusi lengkap `12x12` tersimpan di `reports/test_metrics.json` dan 25 kesalahan prediksi berkeyakinan tertinggi tersimpan di `reports/test_errors_top.csv`.

## 27. Error Analysis dan Results Interpretation

- **Tumpang Tindih Lintas-Kategori Alami:** Banyak makalah arXiv berstatus *multi-label* (misalnya `cs.LG` + `stat.ML` + `cs.AI`). Memaksa 1 label utama (*primary topic*) membuat model sering menukar `cs.AI` dengan `cs.LG`/`cs.CL`, tetapi **Top-3 Accuracy sebesar `95,61%`** membuktikan model hampir selalu menangkap bidang yang relevan di 3 peringkat teratas.
- **Sensitivitas Kelas Minoritas:** Kelas dengan *support* test kecil (`cs.HC: 9`, `stat.ME: 12`, `cs.SE: 14`) memiliki *precision* rendah (`0,21–0,31`) akibat *class-weighted loss* yang menaikkan *recall* (`0,43–0,56`) dengan konsekuensi *false positive*.
- **Celah Validasi ke Test:** Penurunan Macro-F1 dari `0,6652` (val) ke `0,6184` (test) wajar terjadi ketika ada beberapa kelas ber-support sangat kecil (fluktuasi 2–3 sampel pada `cs.HC`/`stat.ME` langsung memengaruhi Macro-F1).

## 28. Model Artifacts dan Inference Contracts

| Berkas | Format | Peran |
|---|---|---|
| `models/lecture_topic_classifier.onnx` | ONNX Opset 17 | Champion `TopicMLP` untuk inferensi CPU (`diff = 2.98e-07`, `0,03 ms` median CPU) |
| `models/text_featurizer.joblib` | Joblib (`dict`) | Bundel *train-only* `TfidfVectorizer` (`15.000`) + `TruncatedSVD` (`192`) + daftar `classes` |
| `models/svd_mlp_pytorch.pt` | PyTorch `state_dict` | Checkpoint bobot PyTorch `TopicMLP` |
| `models/tfidf_logreg.joblib` | Joblib (`LogisticRegression`) | Artefak model pembanding linear terbaik (`Val Macro-F1 = 0,6626`) |
| `models/model_metadata.json` | JSON | Metadata proyek, urutan 12 kelas, dimensi fitur, dan hasil validasi ONNX |

- **Kontrak Tensor ONNX:** Input `svd_features` (`float32`, `[batch, 192]`) -> Output `logits` (`float32`, `[batch, 12]`), kemudian diterapkan *softmax* untuk mendapatkan probabilitas 12 kelas.

## 29. Backend dan API Capabilities

Backend modular di `backend/app/` menyediakan:
- `GET /api/health` — Status kesiapan model ONNX, nama champion, dan daftar 12 kelas.
- `GET /api/metrics` — Memuat metrik asli dari `reports/` dan `models/model_metadata.json`.
- `GET /api/presets` — Menyediakan 5 contoh abstrak akademik dan katalog deskripsi 12 topik arXiv.
- `POST /api/classify` — Klasifikasi 1 teks (`title`, `abstract`, `top_k`, `confidence_threshold`), mengembalikan *primary topic*, *top-k*, probabilitas 12 topik, *top TF-IDF keywords*, dan rincian latensi CPU.
- `POST /api/classify/batch` — Klasifikasi batch JSON hingga 50 item.
- `POST /api/classify/csv` — Unggah berkas `.csv` (maks. 2 MB, maks. 50 baris) untuk *batch routing*.
- `GET /api/history`, `DELETE /api/history`, `GET /api/history/csv` — Riwayat sesi sementara di RAM dan ekspor CSV.

## 30. Frontend dan User Workflow

Antarmuka **Lecture Topic Classifier Studio** (`frontend/src/`) terdiri dari 3 kolom:
1. **ControlRail (Kiri):** Input judul & abstrak, 5 tombol *Quick Academic Presets*, slider *Min Confidence Guard* (`20%–85%`), pilihan *Top-K Suggestions* (`Top 3 / Top 5 / All 12`), dan unggah *Batch CSV*.
2. **ClassificationViewport (Tengah):** Kartu *Primary Topic Routing* + badge `CONFIDENT` / `LOW CONFIDENCE`, kartu *Top-K Recommended Topics*, chip *Top TF-IDF Signal Terms*, dan grafik batang probabilitas 12 topik.
3. **TelemetryRail (Kanan):** Rincian latensi CPU (`TF-IDF+SVD`, `ONNX`, `POST`), KPI *Held-Out Test*, grafik *Validation Macro-F1*, dan *Routing Log* dengan ekspor CSV.

## 31. Repository Structure Aktual

```text
lecture-topic-classifier/
├── README.md
├── AGENTS.md
├── LICENSE
├── .gitignore
├── .env.example
├── notebooks/
│   ├── README.md
│   └── day64_lecture_topic_classifier.ipynb
├── models/
│   ├── README.md
│   ├── lecture_topic_classifier.onnx
│   ├── text_featurizer.joblib
│   ├── svd_mlp_pytorch.pt
│   ├── tfidf_logreg.joblib
│   └── model_metadata.json
├── reports/
│   ├── README.md
│   └── (artifact_manifest.json, dataset_audit.json, auxiliary_sources_audit.json,
│        experiment_config.json, history_svd_mlp_pytorch.csv, leakage_audit.json,
│        onnx_validation.json, split_summary.csv, test_errors_top.csv,
│        test_metrics.json, test_per_class_metrics.csv, validation_comparison.csv,
│        validation_selection.json)
├── assets/
│   ├── README.md
│   ├── plots/ (01_dataset_overview.png, 02_learning_curves.png, 03_test_evaluation.png)
│   ├── screenshots/ (Screenshot 2026-12-17 135343.png)
│   ├── diagrams/ (inference_pipeline.mmd)
│   └── examples/ (.gitkeep)
├── backend/
│   ├── README.md
│   ├── AGENTS.md
│   ├── requirements.txt
│   ├── app/
│   └── tests/ (test_api.py)
├── frontend/
│   ├── README.md
│   ├── AGENTS.md
│   ├── package.json
│   └── src/
├── docs/
│   ├── README.md
│   ├── id/ (11 berkas dokumentasi Bahasa Indonesia)
│   └── en/ (11 berkas dokumentasi English)
└── scripts/
    ├── README.md
    └── verify_repo.py
```

## 32. Hardware / Software Requirements

- **Inferensi Lokal (Tanpa GPU):** CPU modern, RAM minimal 2 GB, Python `3.10+` (teruji di Python `3.11.9` Windows), `onnxruntime`, `scikit-learn`, `joblib`, `fastapi`, `uvicorn`, dan Node.js `18+` untuk build frontend.
- **Pelatihan Ulang Notebook:** GPU NVIDIA (teruji di Kaggle `Tesla T4`), Python `3.13`, PyTorch `2.11+`.

## 33. Installation dan Environment Setup

```powershell
git clone https://github.com/MENSTRUE/lecture-topic-classifier.git
Set-Location lecture-topic-classifier
pip install -r backend\requirements.txt

Set-Location frontend
npm install
Set-Location ..
```

## 34. How to Run dan Example Commands

```powershell
# 1. Build frontend ke frontend/dist/
Set-Location frontend
npm run build
Set-Location ..

# 2. Jalankan FastAPI + ONNX CPU
$env:PYTHONPATH = "$PWD\backend"
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

Buka **`http://localhost:8000`** di browser, atau uji langsung via PowerShell:

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/health"
```

## 35. End-to-End Testing

Hasil pengujian terverifikasi di lingkungan lokal (`Windows`, Python `3.11.9`):

```powershell
python scripts\verify_repo.py
# Output terverifikasi:
# VERIFY PASS | Champion=svd_mlp_pytorch | Test Macro-F1=0.6184 | Top-3 Acc=0.9561 | Dummy Inference=cs.CV (1, 12)

$env:PYTHONPATH = "$PWD\backend"
pytest backend\tests -v
# Output terverifikasi: 5 passed in 1.96s
```

## 36. Reproducibility dan Experiment Lineage

Eksperimen dikunci pada `seed = 42` (`notebooks/day64_lecture_topic_classifier.ipynb`) dengan daftar checksum SHA-256 seluruh artefak di `reports/artifact_manifest.json`. Panduan pemulihan dan verifikasi hash tersedia di [docs/id/reproducibility.md](docs/id/reproducibility.md).

## 37. Deployment Readiness dan Guidance

- **Status:** **Research Prototype / Local CPU Workbench** yang siap dijalankan di *single-node* lokal. Belum dilengkapi autentikasi pengguna, *rate limiting*, atau penyimpanan basis data permanen. Lihat [docs/id/deployment.md](docs/id/deployment.md) dan [docs/en/deployment.md](docs/en/deployment.md).

## 38. Security, Privacy, dan Data Handling

- **Zero Disk Retention:** Teks abstrak dan file CSV yang diunggah didekode sementara di memori (`io.StringIO`), tidak ditulis ke disk, dan tidak dikirim ke API eksternal.
- **Batasan Ukuran Input:** Panjang abstrak dibatasi (`10–15.000` karakter), batch JSON dibatasi `50` item, dan unggahan CSV dibatasi `2 MB` / `50` baris.

## 39. Known Limitations

1. **Ketidakseimbangan Kelas Minoritas:** Kelas kecil (`stat.ME`, `cs.SE`, `cs.HC`) memiliki F1 rendah (`0,30–0,40`) dibanding kelas mayoritas (`cs.RO` `0,8969`, `cs.CV` `0,8532`).
2. **Pemetaan Single-Label dari Korpus Multi-Label:** Mengambil kategori pertama (*primary topic*) menyederhanakan makalah lintas bidang (misalnya `cs.AI` vs `cs.LG` vs `stat.ML`).
3. **Domain Bahasa Inggris arXiv:** Teks kuliah berbahasa Indonesia atau di luar domain ilmu komputer/statistika berada di luar distribusi latih (*out-of-domain*).
4. **Near-Duplicate Tidak Tersaring:** Deduplikasi MD5 hanya membuang duplikat biner eksak, bukan revisi abstrak yang sedikit diubah.

## 40. Claim Boundaries

- **Terverifikasi:** Klasifikasi 12 topik pada *held-out test* arXiv (`n = 1.298`: Macro-F1 `0,6184`, Top-3 Acc `0,9561`), paritas ONNX (`diff = 2.98e-07`, `0,03 ms` CPU), `verify_repo.py` lulus, `5/5` uji `pytest` lulus, dan UI Studio berjalan lokal di `http://localhost:8000`.
- **Tidak Diklaim:** Kesiapan produksi skala kampus, klasifikasi materi Bahasa Indonesia, transkripsi audio (ASR), atau peringkasan generatif.

## 41. Roadmap dan Improvement Priorities

- **P1 (Prioritas Tinggi):** Dukungan klasifikasi *multi-label* sejati (`sigmoid` + threshold per kelas) agar makalah lintas disiplin seperti `cs.LG + stat.ML` tidak dipaksa memilih 1 label tunggal.
- **P2 (Prioritas Menengah):** Penambahan korpus catatan kuliah non-arXiv dan *fine-tuning* model multibahasa (Indonesia–Inggris) dengan *near-duplicate detection* (MinHash/SimHash).
- **P3 (Prioritas Lanjutan):** Ekspor laporan ringkas per silabus dan konektor ekspor kompatibel LMS.

## 42. Troubleshooting

- **`ModuleNotFoundError: No module named 'app'`:** Set `$env:PYTHONPATH = "$PWD\backend"` sebelum menjalankan `uvicorn` atau `pytest`.
- **`InconsistentVersionWarning` dari scikit-learn saat memuat `text_featurizer.joblib`:** Normal jika versi minor `scikit-learn` lokal sedikit berbeda dari Kaggle; backend telah menanganinya dengan aman, namun untuk konsistensi penuh gunakan `scikit-learn>=1.5.0,<2.0`.
- **Port 8000 sudah dipakai:** Jalankan pada port lain dengan `--port 8001`.

## 43. FAQ

- **Apakah saya perlu GPU untuk menjalankan aplikasi?** Tidak. Seluruh inferensi (`TF-IDF + SVD + ONNX`) berjalan di CPU biasa dalam hitungan milidetik (`~7,58 ms` *end-to-end*).
- **Mengapa Top-3 Accuracy (`95,61%`) jauh lebih tinggi dari Macro-F1 (`0,6184`)?** Karena makalah arXiv sering memiliki 2–3 kategori sah sekaligus; ketika model menempatkan kategori utama di posisi #2, Top-1 F1 menilainya salah, tetapi Top-3 tetap menangkapnya dengan akurat.

## 44. License dan Third-Party Attribution

- **Lisensi Kode:** MIT License ([LICENSE](LICENSE)).
- **Atribusi Dataset Hulu:** [`spsayakpaul/arxiv-paper-abstracts`](https://www.kaggle.com/datasets/spsayakpaul/arxiv-paper-abstracts) dan [`shree0910/arxiv-aiml-research-papers-20252026`](https://www.kaggle.com/datasets/shree0910/arxiv-aiml-research-papers-20252026) (periksa lisensi pada masing-masing halaman Kaggle).

## 45. References dan Additional Documentation

- **Dokumentasi Bilingual Lengkap:**
  - **Bahasa Indonesia (`docs/id/`):** [README](docs/id/README.md) · [Dataset Provenance](docs/id/dataset_provenance.md) · [Methodology](docs/id/methodology.md) · [Experiments](docs/id/experiments.md) · [Model Card](docs/id/model_card.md) · [Evaluation](docs/id/evaluation.md) · [Architecture](docs/id/architecture.md) · [Reproducibility](docs/id/reproducibility.md) · [Deployment](docs/id/deployment.md) · [Limitations](docs/id/limitations.md) · [Troubleshooting](docs/id/troubleshooting.md)
  - **English (`docs/en/`):** [README](docs/en/README.md) · [Dataset Provenance](docs/en/dataset_provenance.md) · [Methodology](docs/en/methodology.md) · [Experiments](docs/en/experiments.md) · [Model Card](docs/en/model_card.md) · [Evaluation](docs/en/evaluation.md) · [Architecture](docs/en/architecture.md) · [Reproducibility](docs/en/reproducibility.md) · [Deployment](docs/en/deployment.md) · [Limitations](docs/en/limitations.md) · [Troubleshooting](docs/en/troubleshooting.md)
