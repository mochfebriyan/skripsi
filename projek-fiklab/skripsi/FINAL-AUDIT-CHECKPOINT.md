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
| Revisi pembimbing kedua (27 Nov 2026) | Mengikuti ringkasan revisi proposal Febriyan. Google Docs: Tab 9, *DAFTAR PUSTAKA*, dan *Lampiran* diberi tanda revisi (coret berlatar merah = dihapus, latar hijau = ditambah) dan tab baru *Ringkasan Revisi* (`t.2zrv2jifakxp`). Isi: wawancara terstruktur tertulis (5 → 19 Nov 2026), kondisi saat ini hanya dari studi dokumen, Lampiran 1 diberi judul baru dan nomor U1–U10 (jawaban dicocokkan dengan xlsx: sama persis), batasan 1 dan kepemilikan bersama `labfik_core`, KNF-PRK-09, kontribusi, Tabel 2.14 Kriteria Keberhasilan (tabel lama jadi 2.15 dan 2.16), SUS ≥ 70 (Bangor et al., 2008), rencana cadangan. Repo `naskah-proposal-praktikum.md` = Docs versi bersih |
| Audit penguji setelah revisi (27 Nov 2026) | Klaim kontribusi dan kriteria keberhasilan 1 dibatasi pada kriteria Tabel 2.7/2.12 (kalibrasi dan keabsahan isi di luar pemeriksaan sistem); rencana cadangan ditambah ketergantungan ketiga, yaitu master Bahan C-13 (cadangan: nama dan satuan, sesuai brief). Situs FIK tidak dapat diakses dari lingkungan audit, sehingga fakta 8 laboratorium dan formulir daring tetap dirujuk ke Lampiran 1 |
| Audit menyeluruh akhir (28 Nov 2026) | Naskah final dibaca ulang dari sampul sampai Lampiran 2; sitasi 20/20 ada di pustaka; kode P/U yang dirujuk cocok dengan jawaban Lampiran 1; Lampiran 2 berisi 54 KF (43 Inti, 11 Pelengkap, nomor 50 kosong) sesuai Tabel 2.4, 2.5, dan 2.7; 28 use case sesuai Tabel 2.10; angka Tabel 2.16 dihitung ulang. Pustaka dicek ke halaman jurnal, PDF artikel, dan doi.org. Perbaikan bertanda revisi: (1) subbab 1.5, frasa "persetujuan akhir lembar wawancara masih menunggu KaLab" dihapus karena bertentangan dengan 2.1.1 (jawaban tertulis diterima 19 Nov 2026); (2) DOI Aditia et al. (2023) tidak terdaftar di doi.org, diganti alamat artikel. Subjudul Wazlawick sempat diubah ke "Agile modeling" lalu dikembalikan karena halaman Elsevier menulis *Modeling with BPMN, OCL, IFML, and Python* (pustaka Febriyan masih memakai "Agile"). Setyoko et al. tetap (Raharjo, Fitriani sesuai publikasi lain kedua penulis). Word/PDF dibangun ulang: 65 halaman, 83 entri daftar sesuai halaman |

Rincian perbaikan: [design-class-praktikum.md](../rancangan/design-class-praktikum.md) 11.9. Keputusan terbuka: [final-open-decisions.md](final-open-decisions.md) OD-16 sampai OD-20.
