# Keterbatasan & Batas Klaim

1. **Ketidakseimbangan Kelas Minoritas:** Kelas kecil (`stat.ME: 12`, `cs.SE: 14`, `cs.HC: 9` pada test) memiliki skor F1 `0,30–0,40`.
2. **Simplifikasi Single-Label:** Makalah arXiv sering memiliki lebih dari satu kategori valid; proyek ini memprediksi 1 *primary topic* namun memitigasinya lewat **Top-3 Recommendations (`95,61%` Top-3 Acc)**.
3. **Batas Domain & Bahasa:** Dilatih khusus pada abstrak akademik Bahasa Inggris (arXiv); belum dievaluasi pada catatan kuliah Bahasa Indonesia atau bidang non-CS/Statistika.
4. **Near-Duplicate:** Deduplikasi MD5 hanya menghapus duplikat biner eksak, bukan parafrase atau revisi minor abstrak.
5. **Batas Klaim:** Tidak mengklaim kesiapan produksi LMS kampus, ASR audio, maupun peringkasan teks generatif.
