# Dataset Provenance & Dataset Card — Day 64

## 1. Sumber Dataset Hulu Asli (Terverifikasi)
Proyek ini menggabungkan dua dataset publik arXiv di Kaggle ke dalam bundel input notebook `wafabila/day-64-dataset`:

1. **arXiv Paper Abstracts (`arxiv_abstracts_multilabel`)**
   - **URL Asli:** https://www.kaggle.com/datasets/spsayakpaul/arxiv-paper-abstracts
   - **File & Volume:** `arxiv_data.csv` (`51.774` baris; kolom `titles`, `summaries`, `terms`) dan `arxiv_data_210930-054931.csv` (`56.181` baris; kolom `titles`, `abstracts`, `terms`).
2. **7700+ Latest ArXiv AI/ML Research Papers 2025–2026 (`arxiv_aiml_7700`)**
   - **URL Asli:** https://www.kaggle.com/datasets/shree0910/arxiv-aiml-research-papers-20252026
   - **File & Volume:** `arxiv_ai_ml_papers.csv` (`7.701` baris; kolom `title`, `abstract`, `primary_category`).
3. **Bundel Gabungan Kaggle Notebook:** `/kaggle/input/datasets/wafabila/day-64-dataset/day64_lecture_topic_classifier`.

## 2. Audit, Deduplikasi & Pembagian Data
- **Total Baris Mentah:** `115.656` baris gabungan.
- **Deduplikasi MD5 Sebelum Split:** **`66.702` duplikat biner eksak dibuang** (karena tumpang tindih besar antara `arxiv_data.csv` dan `arxiv_data_210930-054931.csv`).
- **Korpus Bersih Digunakan:** `8.651` dokumen unik lintas Top-12 topik (`min_class_samples = 30`, batas `max_total_rows = 20.000` dengan *cap* `1.666` per kelas).
- **Split Berstrata (`seed = 42`):** Train `6.055` (70%), Validation `1.298` (15%), Held-Out Test `1.298` (15%).

## 3. Lisensi, Lokasi Penyimpanan & Cara Memperoleh Kembali
- **Lisensi:** Status lisensi eksak kedua sumber Kaggle **belum tercatat secara formal** di `reports/dataset_audit.json`; periksa halaman lisensi resmi pada kedua URL Kaggle di atas sebelum penggunaan komersial.
- **Penyimpanan:** Folder `datasets/` dikecualikan di `.gitignore` dan tidak disimpan di GitHub.
- **Cara Memperoleh Kembali:** Unduh kedua dataset melalui tautan Kaggle di atas (atau melalui Kaggle CLI `kaggle datasets download -d spsayakpaul/arxiv-paper-abstracts` dan `kaggle datasets download -d shree0910/arxiv-aiml-research-papers-20252026`), lalu letakkan pada struktur folder `arxiv_abstracts_multilabel/` dan `arxiv_aiml_7700/`.
