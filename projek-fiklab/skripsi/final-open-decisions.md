# Keputusan Terbuka Final (Modul Pelaksanaan Praktikum)

20 November 2026 · Herrens · PKG-15, 16, 17, 18, 19, 20

**Status: DRAF.** Bahan kerja, tidak masuk naskah. Daftar keputusan yang **masih** terbuka setelah rekonsiliasi wawancara KaLab ([rekonsiliasi-wawancara-kalab-praktikum.md](../analisis/rekonsiliasi-wawancara-kalab-praktikum.md)). Dibatasi sepuluh butir: hanya yang mengubah rancangan atau naskah bila jawabannya berbeda dari rekomendasi. Penanda lain yang lebih kecil tetap di [catatan-validasi-bab-i-ii.md](catatan-validasi-bab-i-ii.md).

Rancangan dan naskah **tidak menunggu** daftar ini: setiap butir sudah memakai rekomendasinya sebagai nilai sementara dan ditandai di dokumen terkait.

---

## Konfirmasi KaLab

| ID | Pertanyaan/Keputusan | Dampak | Mengapa Belum Diputuskan | Rekomendasi |
|---|---|---|---|---|
| OD-01 | Apakah lembar wawancara `docs/Wawancara_FIKLAB_Compliance_draft_terisi.xlsx` sudah final dan disetujui KaLab sebagai jawaban resmi? | Klasifikasi "TERKONFIRMASI KALAB" di rekonsiliasi (R1–R15); kutipan wawancara di Bab II 2.1; lampiran wawancara | Nama berkas masih "draft"; sheet Panduan Validasi menyatakan jawaban berisi alur atau rekomendasi adalah usulan tata kelola, bukan praktik saat ini | Minta KaLab memeriksa dan menyetujui lembar itu (paraf atau pesan tertulis). Sementara itu naskah mengutipnya sebagai "arahan KaLab", bukan fakta *as-is* |
| OD-02 | Bolehkah angka agregat dari data nyata (222 baris kelas, 1.147 laporan, cakupan 64–75%, kelas tanpa asisten 42–56%, 13% durasi tidak valid) dikutip di proposal? | Bab I 1.1–1.2 dan Bab II 2.1.2 | Data berasal dari sheet alokasi dan formulir asistensi yang berisi data pribadi; izin belum diminta | Minta izin KaLab. Bila tidak diizinkan, angka diganti uraian kualitatif ("sebagian besar", "sekitar separuh") tanpa mengubah rancangan |
| OD-03 | Siapa pejabat pengesah jadwal praktikum per periode? (P5: "perlu ditetapkan") | Aktor di activity A1, data wewenang `jadwal_praktikum`, UC-PRK-04 | KaLab sendiri menyatakan pejabatnya belum ditetapkan | Tetap **Kepala Laboratorium** sebagai nilai awal. Rancangan tidak berubah bila pejabatnya lain, cukup data `labfik.jabatan.wewenang` |
| OD-06 | Bolehkah jurnal sesi di sistem menggantikan formulir asistensi (dasar rekap honor) bila semua elemen bukti tercakup? (P13) | Batasan masalah 5; kebiasaan asisten mengisi dua formulir; beban pengisian | P13 mensyaratkan persetujuan unit berwenang; unitnya belum disebut | Tidak mengubah rancangan: rekap honor tetap di luar cakupan. Ajukan sebagai saran pengembangan; di proposal cukup disebut bahwa jurnal *dapat* menjadi dasar rekap setelah disetujui |

## Konfirmasi pembimbing

| ID | Pertanyaan/Keputusan | Dampak | Mengapa Belum Diputuskan | Rekomendasi |
|---|---|---|---|---|
| OD-04 | Persetujuan judul: "Kustomisasi Modul Odoo untuk Pengelolaan Pelaksanaan Praktikum Berbasis Instrumen Monev Laboratorium (Studi Kasus: Laboratorium FIK UPN "Veteran" Jakarta)" | Halaman judul, Bab I, nama berkas | Belum dibahas di bimbingan; judul lama terlalu sempit untuk enam PKG | Ajukan judul ini di bimbingan berikutnya bersama ringkasan cakupan Inti/Pelengkap |
| OD-05 | Aturan skor: PKG-19 dibuktikan lewat tautan LeADS per kelas dan rekap kelengkapan per kelas (persentase per praktikan ditetapkan penilai); PKG-20 hanya menunjukkan kriteria tertinggi yang lengkap secara data | Batasan masalah 8; AB-PRK-33, 34, 36; luaran status monev | Menyangkut tafsir instrumen; sejak wawancara P15 impor nilai dihapus, sehingga persentase PKG-19 tidak lagi dihitung penuh oleh sistem | Pertahankan: sistem adalah alat pembuktian, skor ditetapkan penilai (CLAUDE.md bagian 3). Sampaikan bahwa ini mengikuti arahan KaLab "nilai individu tidak disalin" |
| OD-07 | Metode pengembangan (Bab I lama menyebut *agile*) dan instrumen UAT (SUS) | Bab II 2.2.4 dan 2.4.3; Bab III nanti | Perlu seragam satu kelompok dan arahan pembimbing | Usulkan metode prototipe bertahap (sesuai jenis TA Prototipe/Proyek) dan SUS; tandai [KONFIRMASI] sampai disetujui |

## Konfirmasi kelompok

| ID | Pertanyaan/Keputusan | Dampak | Mengapa Belum Diputuskan | Rekomendasi |
|---|---|---|---|---|
| OD-08 | (a) Field hitung Sesi (`is_terpublikasi`, `is_ditunda`, `is_terlewat`) ditambahkan `labfik_praktikum` lewat `_inherit`, bukan di Core; (b) master Bahan (C-13) masuk Core; (c) admin/sekretariat lab memakai grup `labfik_laboran` (wawancara P19) | Kontrak Core C-9 dan bagian 5, DCD-1, DCD-3, grup akses | Butuh persetujuan Febriyan (pemilik kontrak Core) dan kelompok Aset; branch lain tidak boleh diubah sepihak | Sampaikan sebagai usulan tertulis ke Febriyan dan Zahir (isi di [audit-praktikum.md](../rancangan/audit-praktikum.md) bagian I dan isu CM no. 2). Beri tahu Zahir bahwa Sesi kini `terlaksana` saat jurnal diverifikasi (nilai `state` tidak berubah). Rancangan Praktikum tetap memakai usulan ini |

## Ketersediaan data

| ID | Pertanyaan/Keputusan | Dampak | Mengapa Belum Diputuskan | Rekomendasi |
|---|---|---|---|---|
| OD-09 | Nilai awal pengaturan dan master: ambang durasi minimal sesi, batas hari pengiriman jurnal, sah tidaknya sesi daring, daftar dan kapasitas delapan ruang lab | Pengaturan Praktikum (AB-PRK-21, 22), master Ruang (AB-PRK-03), data uji | Wawancara P12 tidak menyebut angka; daftar ruang resmi belum diterima | Pakai nilai sementara yang ditandai [ASUMSI] di data uji (mis. ambang 80%, batas 2 hari, daring tidak sah). Angka ini pengaturan, jadi tidak mengubah rancangan |

## Batasan teknis

| ID | Pertanyaan/Keputusan | Dampak | Mengapa Belum Diputuskan | Rekomendasi |
|---|---|---|---|---|
| OD-10 | Cara menyisipkan gambar diagram ke naskah Google Docs | Bab II 2.3 (gambar activity, state machine, use case, *class diagram*) | API Google Docs hanya menerima gambar dari URL publik; berkas di Drive tidak dibuat publik tanpa izin pemilik | Sisipkan manual dari folder Drive "gambar bab ii praktikum (sumber sisipan)" pada penanda gambar di naskah. Jangan membuat berkas publik hanya untuk keperluan ini |

---

## Yang sudah diputuskan dan tidak lagi terbuka

- *Sequence diagram* tidak dipakai di naskah (keputusan kelompok, 19 Nov 2026). SSD dan katalog operasinya tetap bahan kerja.
- Verifikasi jurnal oleh dosen kelas, penghapusan impor nilai, persetujuan modul oleh dosen koordinator MK, pemeriksaan kesiapan per sesi, PKG-17 bersyarat (rekonsiliasi R1–R9, R11).
- Register insiden, survei pelaksanaan asisten, dan penyelarasan EDOM tidak dirancang (batasan masalah 6).
