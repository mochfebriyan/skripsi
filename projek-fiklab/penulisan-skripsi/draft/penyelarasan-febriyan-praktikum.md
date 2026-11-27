# Penyelarasan Proposal Praktikum dengan Proposal Febriyan

24 November 2026 · Herrens · PKG-15, 16, 17, 18, 19, 20
**Status: DRAF.** Bahan kerja, tidak masuk naskah. Acuan: `Proposal-Skripsi-Febriyan.docx` di `febriyan-skripsi` (`99d29a8`, hanya dibaca). Naskah yang diselaraskan: tab "Tab 9" dokumen *Pendahuluan Skripsi Herrens*; salinan teksnya di [naskah-proposal-praktikum.md](naskah-proposal-praktikum.md).

Yang diikuti dari proposal Febriyan adalah **susunan**: urutan subbab, jenis dan urutan tabel serta diagram, dan cara menjelaskan diagram. Isi tetap milik modul Praktikum.

## 1. Pemetaan diagram

| Diagram Febriyan | Diagram Praktikum | Kesesuaian | Perbaikan |
|---|---|---|---|
| Gambar 2.1 Package Addon | Gambar 2.1 Package Addon | Sesuai | Baru dibuat (`package-praktikum.drawio`); menggantikan tabel susunan addon. Isi tabel lama dipindah ke paragraf "Berdasarkan Gambar 2.1" |
| Gambar 2.2 Water-Scrum-Fall | Gambar 2.2 Water-Scrum-Fall | Sesuai | Baru dibuat (`metode-praktikum.drawio`); teks 2.2.4 disusun ulang menjadi tiga tahap, kegiatan sprint, dan pembagian sprint |
| Gambar 2.3–2.6 Activity (4) | Gambar 2.3–2.7 Activity (5) | Sesuai, jumlah berbeda | Alur tidak diubah; label syarat yang menutupi panah digeser, dan label ⧗ di A5 disamakan dengan S3 ("dievaluasi"). Lima proses karena PKG-15 sampai PKG-20 memiliki persiapan, pemakaian lab, pelaksanaan, perubahan sesi, dan survei; tidak ada yang dapat digabung tanpa mencampur aktor |
| Gambar 2.7–2.8 State Machine (2) | Gambar 2.8–2.10 State Machine (3) | Sesuai, jumlah berbeda | Transisi tidak diubah; label "verifikasi jurnal" di S1 yang tertutup label lain dan label S2 dirapikan. Transisi hapus sesi sekarang dijelaskan di 2.3.1.6. Tiga objek bisnis berganti status: sesi, pengajuan, dan survei |
| Tabel 2.8 Status × Transisi | Tabel 2.8 Status × Transisi Sesi | Sesuai | Nomor disamakan |
| Gambar 2.9–2.11 Use Case (3) | Gambar 2.11–2.13 Use Case (3) | Sesuai | Isi tidak diubah; nama paket tidak lagi tertindih garis, Laboran digambar dua kali di Gambar 2.11, rujukan bab buku dihapus dari Gambar 2.12 |
| Gambar 2.12 DCD Mixin dan Pengesahan | Gambar 2.14 DCD Mixin dan Pengajuan | Sesuai | Urutan dibalik: halaman mixin sekarang paling depan, diikuti Tabel 2.13 Mixin dan Model Turunannya (baru) |
| Gambar 2.13–2.15 DCD per area (3) | Gambar 2.15–2.18 DCD per area (4) | Sesuai, jumlah berbeda | Isi kelas tidak diubah; garis diluruskan dan label yang bertumpuk dipisah; mengikuti empat area data modul |
| Gambar 2.16 Daftar | Gambar 2.19 Daftar Kelas | Sesuai | Baru dipakai (`01-list-kelas.png`), dipotong dari atas |
| Gambar 2.17 Kanban | Gambar 2.20 Kanban Pemakaian Laboratorium | Sesuai | Area kosong di bawah dipotong |
| Gambar 2.18–2.19 Form (2) | Gambar 2.21–2.23 Form (3) | Sesuai, jumlah berbeda | Tidak diubah; tiga form inti sesuai kelas view |
| Gambar 2.20 Kalender | Gambar 2.24 Kalender Sesi | Sesuai | Dipindah ke urutan keenam |
| Gambar 2.21 Pivot | Gambar 2.25 Pivot Laporan Pelaksanaan | Sesuai | Dipindah ke urutan ketujuh; area kosong di bawah dipotong |
| Gambar 2.22 Bagan Jabatan | Tidak ada | Tidak berlaku | Modul Praktikum tidak memiliki hierarki jabatan |
| Gambar 2.23 Laporan Status Monev | Gambar 2.27 Laporan Status Monev | Sesuai | Angka dihitung ulang (bagian 6) |
| Tidak ada | Gambar 2.26 Laporan Jadwal Terpadu | Tambahan | Bukti 1 dan 5 PKG-15 (jadwal terpadu dan rekaman konflik) |

Diagram yang tidak dimasukkan ke naskah: *sequence diagram*/SSD (keputusan kelompok 19 November 2026) dan *conceptual model* (tidak ada di proposal Febriyan; tetap bahan kerja).

## 2. Pemetaan susunan subbab dan tabel

| Bagian Febriyan | Praktikum | Keterangan |
|---|---|---|
| 1.1 (SPMI dan instrumen → kondisi LabFIK → proyek → indikator modul dan temuan → penelitian terdahulu → penelitian ini) | Sama | Paragraf 1.1 diurutkan ulang; penelitian terdahulu dan celahnya digabung |
| 1.2–1.5 | Sama | Tujuan merujuk nomor masalah; manfaat ketiga dan keempat disamakan polanya; 1.5 diselaraskan dengan Tabel 1.1 |
| 2.1 Observasi (metode, kondisi saat ini, kesenjangan, pihak) | 2.1 Observasi Kondisi Berjalan (AS-IS) | Febriyan **memiliki** 2.1 Observasi, tetapi tidak menguraikan proses yang berjalan karena prosesnya belum ada. Praktikum sudah berjalan, sehingga 2.1.2 menguraikan prosesnya dari jadwal sampai evaluasi |
| 2.1.1 studi dokumen → Tabel 2.1 → wawancara | Sama | Paragraf wawancara dipindah ke setelah tabel |
| 2.2.1 + Gambar 2.1; 2.2.2 + Tabel 2.4; 2.2.3 + Tabel 2.5–2.7; 2.2.4 + Gambar 2.2; 2.2.5 | Sama | Tabel 2.4 menjadi Masalah, Tujuan, Fitur; Tabel 2.5, 2.6, dan 2.7 baru (isinya dari `kebutuhan-praktikum.md`) |
| 2.3.1 Proses bisnis | Sama | — |
| 2.3.2 Use case: Tabel 2.9 Aktor (Aktor, Jenis, Keterangan), Tabel 2.10 (Use Case (Aktor), Tujuan, Pascakondisi) | Sama | Kolom kedua tabel disamakan. Eksepsi tidak lagi di Tabel 2.10 karena sudah ada di Tabel 2.11 |
| 2.3.3 Aturan bisnis: Tabel 2.11, Tabel 2.12 Isi Wajib, Tabel 2.13 Pemeriksaan K1–K4 | Tabel 2.11, Tabel 2.12 Pemeriksaan Kriteria Instrumen | Isi wajib sudah menjadi aturan AB-PRK di Tabel 2.11, sehingga tidak dibuat tabel tersendiri |
| 2.3.4 DCD, Tabel 2.14 Mixin, Keterlacakan | 2.3.4 DCD, Tabel 2.13 Mixin, 2.3.4.6 Keterlacakan | — |
| 2.3.5 Desain antarmuka | Sama | Urutan tampilan disamakan |
| 2.4.1 Black box, 2.4.2 Kecocokan, 2.4.3 UAT | Sama | Tabel 2.16 (sebelumnya 2.15) disamakan kolomnya (No, Indikator, Kondisi Data Uji, Hasil) |
| 2.4 Tabel Kriteria Keberhasilan Penelitian (revisi pembimbing kedua, 27 Nov 2026) | 2.4 Tabel 2.14 Kriteria Keberhasilan Penelitian | Ditambahkan mengikuti revisi Febriyan; tabel 2.4 sesudahnya bergeser menjadi 2.15 dan 2.16 |
| 2.4.4 Uji alur dokumen nyata | Tidak ada | Laboratorium tidak memegang jadwal bertanggal yang nyata, sehingga uji serupa tidak dapat dijanjikan |

## 3. Perbedaan yang sengaja dipertahankan

1. 2.1.2 lebih panjang karena memuat proses berjalan beserta angka agregat D2 dan D3.
2. Jumlah diagram lebih banyak (27 gambar, Febriyan 23) karena enam indikator.
3. Nama proyek "LabFIK Compliance" mengikuti CLAUDE.md; proposal Febriyan memakai "FIKLAB Compliance" (VG-05, keputusan kelompok).
4. Metode Water-Scrum-Fall mengikuti Febriyan dan masih menunggu pembimbing (OD-07).
5. Nama lajur "Pengisi Jurnal" dan "Pengaju" di activity A3 dan A4 tidak diubah; hubungannya dengan aktor abstrak Petugas Praktikum dijelaskan di 2.3.2.1.

## 4. Hasil verifikasi naskah

| Pemeriksaan | Hasil |
|---|---|
| Isi Tab 9 (ekspor docx) terhadap suntingan yang dikirim | 1.467 paragraf dan sel, 0 perbedaan |
| Format paragraf, keterangan gambar, dan tabel terhadap spesifikasi | Tidak ada penyimpangan, kecuali Tabel 1.1 yang ditempel Herrens dan sengaja memakai TNR 8 |
| Huruf miring istilah asing | 0 kemunculan terlewat dari daftar istilah |
| Daftar gambar dan tabel terhadap keterangan di isi | 42 entri sama (26 gambar, 16 tabel) |
| Rujukan subbab, gambar, tabel | Semua ada dan setiap gambar/tabel disebut di teks |
| Kutipan terhadap daftar pustaka | 19 entri, semuanya dikutip; tidak ada kutipan tanpa entri |
| Tab lain | Daftar Pustaka dan Lampiran sama persis dengan salinan sebelum penyelarasan |
| Halaman | 47: bagian awal 4, Bab 1 5 (Febriyan 5), Bab 2 38 (Febriyan 41) |
| Branch lain | `main` `108accd`, `febriyan-skripsi` `99d29a8`, `zahir-skripsi` `ec80ce9`: tidak berubah |

Cadangan Tab 9 sebelum penyelarasan: folder `Backup Proposal Praktikum` di Documents milik Herrens (docx, pdf, md; 24 November 2026 pukul 12.10), di luar repo.

## 5. Pemeriksaan ulang 25 November 2026

| Hal | Hasil |
|---|---|
| Tab 9 | Tidak ada suntingan luar sejak 24 November; huruf "x" di Tabel 2.1 dihapus; 1.467 paragraf dan sel, 0 perbedaan; 47 halaman |
| Diagram yang tertinggal | Use case 1–3 dan DCD 2–5 masih memuat label atau garis yang bertumpuk; diperbaiki, `validate.py` dan `cek_tampilan.py` bersih, diekspor dan disisipkan ulang (`-v6`) |
| Nomor halaman dan daftar isi | Tidak tersedia lewat Google Docs API. Dibuat versi Word dan PDF dari ketiga tab, di luar repo karena memuat nama dan NIM; daftar isi, daftar gambar, dan daftar tabel berupa field Word |
| Lampiran 3 | Menunggu surat yang ditandatangani (OD-15) |

## 6. Perbaikan logika 25 November 2026

Aturan bisnis ditulis sebagai model yang bisa dijalankan ([logika_praktikum.py](../../tools/praktikum/logika_praktikum.py)); [cek_logika.py](../../tools/praktikum/cek_logika.py) menjalankan 52 skenario *black box* dan 13 kondisi Tabel 2.15 tanpa kegagalan. Ini pemeriksaan rancangan, bukan hasil pengujian sistem.

| Hal | Sebelum | Sesudah |
|---|---|---|
| Bahan | Per versi modul | Per pertemuan (`pertemuan_ke`); pembagi PKG-17 hanya sesi luring terlaksana yang memakai bahan |
| Jadwal terpadu | Kalender dianggap memuat semua kegiatan | Kalender Sesi (2.24) dan Laporan Jadwal Terpadu (2.26) |
| Sesi daring | Tanpa aturan | Tidak diperiksa kesiapannya, tidak masuk pembagi PKG-16/17, presensi laboran tidak wajib (OD-16); A3 diberi cabang |
| Perhitungan | Tanggal acuan, survei, S2, K3 belum tegas | AB-PRK-29, 32, 34 dan Tabel 2.12 dipertegas |
| Keputusan kesiapan | Wajib diisi | Boleh kosong selama penggantian bahan menunggu (AB-PRK-15, 16) |
| Screenshot | Tujuh tampilan bertentangan dengan aturan | Sepuluh tampilan diambil ulang |
| Tab 9 | 47 halaman, 26 gambar | 48 halaman (4 + 5 + 39), 27 gambar; 1.472 paragraf dan sel, 0 perbedaan |
| Lampiran 2 | KF-PRK-12, 15, 16, 36, 39, 41 lama | Disamakan |

## 7. Pemeriksaan sebelum dikumpulkan (25 November 2026)

| Pemeriksaan | Hasil |
|---|---|
| 13 gambar baru di Tab 9 dan Word | Sama dengan berkas `-v7` (dibandingkan per piksel) |
| Gambar (27), tabel (16), subbab, AB, UC | Urut, daftar sama dengan keterangan, tidak ada rujukan hilang |
| Pustaka | 19 entri, semua dikutip |
| Kemiripan kalimat dengan proposal Febriyan (8 kata berurutan) | 9,5% menjadi 7,5% setelah 19 kalimat ditulis ulang; sisanya judul, keterangan, dan istilah |
| Penegasan sesi luring | 1.3, 2.2.2, Tabel 2.4, Tabel 2.5 |
| Pedoman TA FIK 2025 (Prototipe/Proyek) | Lengkap, kecuali Halaman Persetujuan Judul dan Pembimbing (disiapkan sebagai berkas terpisah di luar repo) dan surat riset (OD-15) |
| Judul | 17 kata dan 4 baris di sampul; template FIK membatasi 15 kata dan 3 baris (OD-04) |

## 8. Pemeriksaan diagram dan tampilan (25 November 2026)

| Pemeriksaan | Hasil |
|---|---|
| 10 screenshot terhadap aturan dan antarlayar | Cocok, tidak ada perubahan |
| A1 | Garis *Ganti versi modul lama* bertindih dengan garis masuknya dan menyilang dua panah; dipindah ke dekat *join* |
| A2, A3 | Label menutup tepi kotak; jarak ditambah. A3: guard *siap* dilengkapi *siap setelah perbaikan* |
| A4 | Tiga garis silang dan panah terlalu pendek; *Setujui* dan *Tolak* ditukar sisi |
| S1, S2 | Label menutup garis; guard *ajukan* diperjelas hanya untuk pemakaian (sama dengan tabel status × transisi) |
| UC-1, UC-2 | Garis KaLab dan Laboran menyilang; garis Laboran ke UC-PRK-10 dihapus karena sudah diwarisi dari Petugas Praktikum; UC-2 diperkecil |
| Package | Panah ke `labfik_core` menggantung; kini menempel |
| Metode | Teks menyentuh tepi kotak; panah [selesai] bengkok |
| DCD 1–5 | Ditata ulang (design-class-praktikum.md 11.5) |
| Naskah | Arti panah, segitiga, belah ketupat, dan garis putus-putus ditambahkan di 2.3.4 |
| Tab 9 dan Word | 1.472 paragraf dan sel, 0 perbedaan; Word/PDF 61 halaman |

## 9. Pemeriksaan geometri dan relasi diagram (25 November 2026)

| Pemeriksaan | Hasil |
|---|---|
| Geometri 18 diagram dari SVG ekspor: garis silang, tindih, menembus kotak, ujung lepas, panah pendek, label bertumpuk, garis terlalu dekat | 0 temuan; hanya pohon generalisasi UC-2 yang sengaja menyatu. Pemeriksa diuji pada versi lama dan menemukan kesalahan yang diketahui |
| 592 baris teks DCD terhadap lebar kotak | Semua muat |
| Keputusan, gabungan, fork/join, awal, akhir pada A1–A5 | Derajat masuk dan keluar benar; setiap cabang keputusan ber-*guard* |
| Aktor dan nama 28 use case terhadap Tabel 2.10 | Sama |
| *Method*, *field*, dan AB pada naskah terhadap DCD | Semua ada; 34 AB tampak di DCD |
| Relasi DCD dan teknis Odoo | Tujuh ketidaktepatan diperbaiki (design-class-praktikum.md 11.6) |
| Naskah 2.3.4.1 | Versi modul memakai mail.thread bawaan (semula tertulis tanpa *mixin*) |
| Tab 9, Word, PDF | 1.472 paragraf dan sel, 0 perbedaan; 18 gambar diagram sama dengan sumber (selisih piksel < 1,5 dari 255; gambar berbeda 17); 61 halaman |

## 10. Audit cakupan (*sweet spot*) dan audit akhir (25 November 2026)

| Ukuran | Tata Kelola (4 PKG) | SDM (3 PKG) | Praktikum (6 PKG) |
|---|---|---|---|
| KF (Inti + Pelengkap) | 45 (36 + 9) | 43 (35 + 8) | 54 (43 + 11) |
| KF per indikator | 11,3 | 14,3 | 9,0 |
| *Use case* | 28 | 30 | 28 |
| AB | 25 | 28 | 34 |
| Baris *method* di DCD | 67 | 55 | 87 |

Kesimpulan: total terbesar karena enam indikator, tetapi per indikator paling ringan. Tidak ada KF Inti tanpa kriteria atau bukti instrumen. Tidak ada cakupan yang dipangkas; 2.2.4 kini menyatakan Inti dikerjakan lebih dahulu dan Pelengkap menyusul. Urutan Pelengkap yang paling dulu dilepas bila waktu sempit: KF-52 (bergantung data alat kelompok lain), KF-51 (bergantung `labfik_sdm`), KF-49, KF-21/29, KF-55.

Perbaikan gambar `-v10`: A1, A4, S1, metode, DCD-1, 3, 4 (design-class-praktikum.md 11.7). Teks: 2.3.5.3 (*keputusan siap*), 2.2.4, Lampiran 2 KF-21 dan 29 (aktor KaLab, sama dengan UC-PRK-16). Semua screenshot diambil ulang dari addon tiruan yang diperbaiki; tujuh gambar `-v11` (2.19–2.25) diganti di Tab 9, laporan 2.26 dan 2.27 tidak berubah. Word/PDF dibangun ulang, tetap 61 halaman.
