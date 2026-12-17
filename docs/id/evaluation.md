# Evaluasi Held-Out Test & Analisis Galat

## 1. Ringkasan Metrik Held-Out Test (`n = 1.298`)
- **Macro-F1:** **`0,6184`** (*95% Bootstrap CI:* `0,5771 – 0,6590`)
- **Top-3 Accuracy:** **`0,9561`** (`95,61%`)
- **Balanced Accuracy:** **`0,6505`**

## 2. Performa Per Kelas
- **Topik Terkuat:** `cs.RO` (`F1 = 0,8969`, support `95`), `cs.CV` (`0,8532`, support `250`), `cs.NE` (`0,8267`, support `77`), `cs.IR` (`0,7846`, support `68`).
- **Topik Menengah:** `cs.CL` (`0,7051`), `stat.ML` (`0,6846`), `cs.LG` (`0,6026`), `cs.CR` (`0,5714`).
- **Topik Terlemah:** `cs.AI` (`0,4423`), `cs.HC` (`0,4000`, support `9`), `cs.SE` (`0,3529`, support `14`), `stat.ME` (`0,3000`, support `12`).

## 3. Interpretasi & Analisis Galat
Kesalahan dominan terjadi antara kategori yang secara ilmiah saling beririsan (`cs.LG` <-> `stat.ML` <-> `cs.AI`) karena makalah arXiv aslinya bersifat *multi-label*. Fakta bahwa **Top-3 Accuracy mencapai `95,61%`** menunjukkan model sangat andal sebagai sistem rekomendasi 3 kandidat topik teratas. Daftar 25 kesalahan berkeyakinan tertinggi tersedia di `reports/test_errors_top.csv`.
