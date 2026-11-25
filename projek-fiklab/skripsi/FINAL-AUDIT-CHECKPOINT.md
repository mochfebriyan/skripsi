# Final Audit Checkpoint (Modul Pelaksanaan Praktikum)

25 November 2026 · Herrens · PKG-15, 16, 17, 18, 19, 20

**Status: DRAF.** Bahan kerja, tidak masuk naskah. Baca berkas ini sebelum melanjutkan audit; jangan mengulang yang bertanda selesai.

| Tahap | Hasil |
|---|---|
| Preflight | Branch `herrens-skripsi` (awal `adf62b2`; commit hasil audit `c5cd871`–`090cf55`, belum di-push). Pembanding read-only: `main` `108accd`, `febriyan-skripsi` `99d29a8`, `origin/zahir-skripsi` `ec80ce9`. Tidak ada perubahan di ketiganya sejak audit sebelumnya |
| Wawancara | Isi sama di semua branch kecuali NIM pada sel D5 (OD-19). R1–R15 tercermin; P3, P8, P9 diperbaiki di Bab 2.1 (bukan as-is) |
| Diagram | 18 gambar naskah dirender ulang dan dilihat; A3, S1, S2, S3, DCD-1, DCD-5 diperbaiki; geometri 0 temuan (pewarisan aktor UC-2 berbagi garis, sah di UML) |
| Screenshot | 10 dilihat; 08 NEEDS REVISION, sudah diambil ulang; sisanya VALID |
| Wireframe Sheets | `wireframe-praktikum-labfik` dan `WIreFrame`: OUTDATED, tidak dipakai (OD-20), tidak diubah |
| Uji | `cek_logika.py` 52 + 14, gagal 0; uji anonimitas di Odoo 17: bocor sebelum perbaikan, aman sesudahnya |
| Naskah | Tab 9 sinkron 1472/1472; Word/PDF 62 halaman (25 Nov 23:27, dirakit lewat LibreOffice) |
| Audit independen kedua | Temuan diterapkan ke naskah, dokumen rancangan, diagram (gambar `-v13`), dan model logika; KF-46 tetap Inti dan aktor KF-07 tetap KaLab |
| Lanjutan | Atas izin Herrens, tab *DAFTAR PUSTAKA* dan *Lampiran* ikut diperbaiki (Ulya 2022, KF-PRK-03, KF-PRK-54, Lampiran 3); judul, AB-PRK-32, data uji, dan UAT diperbarui; keputusan kerja dicatat di final-open-decisions |

Rincian perbaikan: [design-class-praktikum.md](../rancangan/design-class-praktikum.md) 11.9. Keputusan terbuka: [final-open-decisions.md](final-open-decisions.md) OD-16 sampai OD-20.
