# Keputusan Terbuka Final (Modul Pelaksanaan Praktikum)

20 November 2026 · Herrens · PKG-15, 16, 17, 18, 19, 20

**Status: DRAF.** Bahan kerja, tidak masuk naskah. Daftar keputusan yang **masih** terbuka setelah rekonsiliasi wawancara KaLab ([rekonsiliasi-wawancara-kalab-praktikum.md](../analisis/rekonsiliasi-wawancara-kalab-praktikum.md)). Dibatasi sepuluh butir: hanya yang mengubah rancangan atau naskah bila jawabannya berbeda dari rekomendasi. Penanda lain yang lebih kecil tetap di [catatan-validasi-bab-i-ii.md](catatan-validasi-bab-i-ii.md).

Rancangan dan naskah **tidak menunggu** daftar ini: setiap butir sudah memakai rekomendasinya sebagai nilai sementara dan ditandai di dokumen terkait.

---

## Konfirmasi KaLab

| ID | Pertanyaan/Keputusan | Dampak | Mengapa Belum Diputuskan | Rekomendasi |
|---|---|---|---|---|
| OD-01 | Apakah lembar wawancara `docs/Wawancara_FIKLAB_Compliance_draft_terisi.xlsx` sudah final dan disetujui KaLab sebagai jawaban resmi? | Klasifikasi "TERKONFIRMASI KALAB" di rekonsiliasi (R1–R15); kutipan wawancara di Bab II 2.1; lampiran wawancara | Nama berkas masih "draft"; sheet Panduan Validasi menyatakan jawaban berisi alur atau rekomendasi adalah usulan tata kelola, bukan praktik saat ini | Minta KaLab memeriksa dan menyetujui lembar itu (paraf atau pesan tertulis). Sementara itu naskah mengutipnya sebagai "arahan KaLab", bukan fakta *as-is* Pembaruan 27 Nov 2026: Herrens mengonfirmasi pertanyaan diserahkan 5 Nov 2026 dan jawaban tertulis lewat Google Sheets diterima 19 Nov 2026; naskah dan Lampiran 1 kini memakai tanggal itu dan menyebut jawaban dimuat tanpa penyuntingan. Persetujuan KaLab atas isi lembar tetap terbuka. 28 Nov 2026: kalimat "persetujuan akhir lembar wawancara masih menunggu KaLab" di subbab 1.5 dihapus karena jawaban ditulis dan dikirim narasumber sendiri; butir ini tetap dicatat di sini, bukan di naskah |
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
- Register insiden, survei pelaksanaan asisten, dan penyelarasan EDOM tidak dirancang (batasan masalah 4).

---

## Pembaruan 24 November 2026 (naskah final di Google Docs "Tab 9")

Naskah proposal ditulis ulang dan dipadatkan di tab "Tab 9" dokumen *Pendahuluan Skripsi Herrens*; salinan teksnya ada di [naskah-proposal-praktikum.md](../penulisan-skripsi/draft/naskah-proposal-praktikum.md). Penanda [KONFIRMASI]/[VALIDASI]/[ASUMSI] tidak lagi ditulis di naskah; keputusan yang masih terbuka dicatat di sini.

| ID | Pertanyaan/Keputusan | Dampak | Nilai yang dipakai di naskah | Rekomendasi |
|---|---|---|---|---|
| OD-07 (diperbarui) | Metode pengembangan | Bab I 1.5, Bab II 2.2.4 | **Water-Scrum-Fall** (Setyoko et al., 2024), empat *sprint* satu bulan, diselaraskan dengan modul Tata Kelola karena addon inti dibangun bersama pada *sprint* pertama. Metode ini keputusan Febriyan untuk modulnya (brief Tata Kelola, 19 Nov 2026), belum keputusan pembimbing | Konfirmasikan ke Pak Widi agar seragam satu kelompok. Bila berbeda, ubah 1.5 (Tabel 1.1) dan 2.2.4 saja |
| OD-11 | Jadwal *sprint* Januari–April 2027 dan pengujian Mei 2027 | Tabel 1.1 | Rencana, mengikuti rentang modul Tata Kelola | Konfirmasi dengan kelompok; sesuaikan bila kalender akademik berbeda |
| OD-12 | Panjang naskah | Seluruh proposal | Perkiraan Bab I–II sekitar 52 halaman ditambah daftar pustaka sekitar 1,5 halaman (Letter, margin 1 inci, TNR 12, spasi 1,15), dan lampiran sekitar 5,5 halaman. Target 30–40 halaman tidak tercapai karena 27 gambar wajib (diagram dan wireframe sesuai catatan bimbingan) dan 14 tabel. Tabel ringkasan KF sudah dihapus karena mengulang Tabel 2.5 dan Lampiran 2. **Diperbarui:** struktur disamakan dengan proposal Febriyan (49 halaman total; Bab I–II 35 halaman): *conceptual model* dan *expanded use case* dilepas, arsitektur addon dipindah ke 2.2.1, subjudul tingkat 4 ditambahkan; perkiraan Bab I–II kini sekitar 49 halaman. **Pemadatan 24 Nov 2026:** format Tab 9 disamakan dengan templat Febriyan (A4, margin 2,5 cm, gambar maks. 385 × 300 pt); latar belakang 11 → 8 paragraf; batasan 9 → 7 butir; tabel kesenjangan, pihak, pemetaan, deskripsi *use case*, katalog AB, mixin, dan skenario uji dipadatkan mengikuti pola tabel Febriyan. Perkiraan Bab I–II 35–40 halaman, satu tab sampai lampiran 41–47 halaman (tanpa sampul dan daftar isi); sudah dirender. **Hasil render 24 Nov 2026:** ekspor PDF Tab 9 = 49 halaman (bagian awal 4, Bab 1–2 38, daftar pustaka 2, lampiran 5), sama dengan total proposal Febriyan (49 halaman). **Keputusan Herrens 24 Nov 2026:** Bab 1–2 boleh lebih dari 40 halaman dan detail yang terpotong dipulihkan; daftar pustaka dan lampiran dipindah ke tab sendiri. Hasil render akhir: Tab 9 43 halaman (bagian awal 4, Bab 1 5, Bab 2 34), daftar pustaka 2, lampiran 9 | Bila perlu lebih pendek: pindahkan Tabel 2.9 Katalog Aturan Bisnis (sekitar 3,7 halaman) dan Tabel 2.8 Deskripsi *Use Case* (sekitar 2 halaman) ke lampiran |
| OD-13 | Judul | Baris judul Tab 9 | "Kustomisasi Modul Odoo untuk Pengelolaan Pelaksanaan Praktikum Berbasis Instrumen Monev Laboratorium (Studi Kasus: Laboratorium FIK UPN "Veteran" Jakarta)" (= OD-04) | Ajukan di bimbingan berikutnya |
| OD-14 | Angka agregat data nyata (OD-02) dikutip tanpa penanda | Bab I 1.1, Bab II 2.1.2, Tabel 2.2 | Dikutip sebagai olahan penulis atas D2 dan D3 tanpa identitas pribadi | Tetap minta izin KaLab; bila tidak diizinkan, ganti dengan uraian kualitatif |
| OD-15 | Lampiran 3 Surat Permohonan Riset | Lampiran | Hanya rujukan ke tab "Surat Riset" | Sisipkan surat yang sudah ditandatangani |

**Untuk disampaikan ke Febriyan (tidak diubah di branch-nya):** daftar pustaka proposal Febriyan menulis "Setyoko, A., Rahardjo, T., & Anita, N. F. (2024)". Nama penulis menurut halaman jurnal JITK 10(1) adalah Aria Setyoko, Teguh Raharjo, dan Anita Nur Fitriani, sehingga entrinya menjadi "Setyoko, A., Raharjo, T., & Fitriani, A. N. (2024)".

## Pembaruan penyelarasan Febriyan (24 November 2026)

Tidak ada keputusan terbuka baru. Panjang naskah (OD-12) sekarang 47 halaman untuk Tab 9: bagian awal 4, Bab 1 5, Bab 2 38; daftar pustaka dan lampiran di tab terpisah. Nomor halaman dan daftar isi dibuat di versi Word/PDF (25 November 2026, di luar repo); huruf "x" di Tabel 2.1 sudah dihapus. Yang masih manual: surat permohonan riset yang ditandatangani (OD-15) dan persetujuan OD lain.

## Pembaruan 25 November 2026 (perbaikan logika)

| ID | Pertanyaan/Keputusan | Dampak | Nilai yang dipakai di naskah | Rekomendasi |
|---|---|---|---|---|
| OD-16 | Apakah sesi daring perlu pemeriksaan kesiapan dan presensi laboran? (pembimbing atau KaLab) | Pembagi PKG-16 dan PKG-17; AB-PRK-13, 19, 32; activity A3 | Tidak: sesi daring tidak memakai ruang lab | Pertahankan. Bila jawabannya ya, cukup menghapus cabang [daring] di A3 dan kata "luring" pada ketiga aturan |
| OD-17 | Kontrak Core C-9 masih menulis Terlaksana = "jurnal terkirim dan valid" (Febriyan, Zahir) | Pembagi PKG-04 modul SDM (AB-SDM-26) ikut berubah | Terlaksana = jurnal **diverifikasi** dosen kelas | Minta Febriyan memperbarui kontrak Core; `kontrak-core.md` tidak diubah dari branch ini |

## Pembaruan 25 November 2026 (audit independen)

| ID | Pertanyaan/Keputusan | Dampak | Nilai yang dipakai di naskah | Rekomendasi |
|---|---|---|---|---|
| OD-18 | P8: status siap atau tunda ditetapkan KaLab atau koordinator yang diberi kewenangan. Bolehkah laboran yang diberi kewenangan menetapkan *siap*? (KaLab) | A3, UC-PRK-11, AB-PRK-15 | Ya: laboran menetapkan siap sebagai petugas yang diberi kewenangan; tunda baru berlaku setelah KaLab menyetujui perubahan sesi | Pertahankan; minta KaLab mengonfirmasi pendelegasian itu |
| OD-19 | Berkas `docs/Wawancara_FIKLAB_Compliance_draft_terisi.xlsx` di `main`, `herrens-skripsi`, dan `zahir-skripsi` masih memuat NIM anggota (sel D5); Febriyan sudah menghapusnya di branch-nya (`a48ddb3`) | Larangan data pribadi (CLAUDE.md bagian 3) | Berkas bersama tidak diubah dari branch ini | Minta Febriyan menerapkan versi bersih di `main` |
| OD-20 | Dua Google Sheets wireframe (19–20 November) sudah usang; yang pertama masih memuat impor nilai per NIM dan Gantt konseptual | Lampiran, konsultasi | Tidak dipakai di naskah; wireframe yang berlaku adalah addon Odoo dan `rancangan/wireframe-praktikum/` | Jangan dilampirkan; arsipkan |

## Keputusan kerja penulis, 25 November 2026 (malam)

Herrens mendelegasikan pemilihan nilai yang paling sesuai *sweet spot*. Ini **keputusan kerja penulis**, bukan persetujuan pembimbing, KaLab, atau kelompok; bila jawaban mereka berbeda, kolom terakhir menunjukkan apa yang berubah.

| ID | Keputusan kerja | Alasan | Bila ditolak, yang berubah |
|---|---|---|---|
| OD-01 | Wawancara dikutip sebagai arahan KaLab, bukan *as-is* | Sesuai sheet Panduan Validasi | Tidak ada |
| OD-02, 14 | Angka agregat tanpa identitas tetap dikutip | Dasar utama identifikasi masalah; tanpa data pribadi | Bab 1.1, 2.1.2, Tabel 2.2 menjadi uraian kualitatif |
| OD-03 | KaLab sebagai pengesah jadwal sementara | Hanya data wewenang | Satu baris data |
| OD-04, 13 | Judul: *Pengembangan Modul Odoo untuk Pelaksanaan Praktikum Berbasis Instrumen Monev pada Laboratorium FIK UPN "Veteran" Jakarta* | Template: maksimum 15 kata dan tiga baris; judul lama 17 kata, yang baru 13; sepola dengan Febriyan | Sampul, Lembar Persetujuan |
| OD-05 | PKG-19 persentase kelas berbukti; PKG-20 kriteria tertinggi yang lengkap | Arahan P15; skor milik penilai | Tabel 2.12, AB-PRK-33 |
| OD-06 | Formulir honor tetap di luar sistem | Bukan kebutuhan kriteria | Tidak ada |
| OD-07, 11 | Water-Scrum-Fall, empat *sprint*, SUS | Sama dengan Febriyan | 1.5 dan 2.2.4 |
| OD-08 | Master di Core, perluasan Sesi di `labfik_praktikum` | Kontrak Core | Penempatan *field* |
| OD-09 | Ambang durasi 80%, batas jurnal 2 hari, sesi daring diizinkan | Daring tetap butuh persetujuan KaLab; nilai berupa pengaturan | Nilai pengaturan dan data uji |
| OD-16 | Sesi daring tidak dihitung di PKG-16 dan 17, **jumlahnya disebutkan di laporan** | Tidak memakai ruang; penilai tetap bisa menghitung ulang | Cabang [daring] A3, AB-PRK-13, 19, 32 |
| OD-17 | Terlaksana = jurnal diverifikasi | Arahan P11; tiga status Core tidak berubah | Kalimat kontrak Core (milik Febriyan) |
| OD-18 | Laboran menetapkan siap sebagai petugas yang diberi kewenangan; tunda lewat KaLab | P8 memberi ruang pendelegasian; beban harian KaLab tidak realistis | Aktor UC-PRK-11 |
| OD-19 | Berkas wawancara bersama tidak diubah dari branch ini | Berkas bersama | Febriyan menerapkan versi bersih |
| OD-20 | Dua Sheets wireframe diberi nama [ARSIP, tidak dipakai] | Usang; wireframe resmi = addon Odoo | Nama berkas |
| UAT | Diterima bila seluruh tugas selesai tanpa kesalahan yang menghentikan proses; rata-rata SUS dibandingkan dengan 81,88 (Anandar, 2026) | Angka diverifikasi di repositori UPNVJ; sama dengan Febriyan | 2.4.3 |

Nilai lama di baris OD-04, OD-09, dan OD-13 di atas digantikan tabel ini.

### Koreksi sitasi, 25 November 2026 (dicek ke PDF artikel)

| Entri | Koreksi | Bukti |
|---|---|---|
| Aji (2024) | Aji, H. S., Aji, A., & Restadianto, Z. (2024) | Halaman 1 PDF memuat tiga penulis; metadata situs hanya satu |
| Nurrohmah & Wiratama (2023) | 2022 | PDF: Vol. 13, No. 2, December 2022 |
| Ulya et al. (2024) | Khair, A., Ulya, D. I., & Amrozi, Y. (2022), 14(2), 9–15 | PDF: urutan penulis dan August 2022 |
| Wazlawick (2024) | Subjudul *Modeling with BPMN, OCL, IFML, and Python* | Elsevier dan Open Library |
| Setyoko et al. (2024) | Tetap: Raharjo dan Fitriani | Halaman pertama artikel (kutipan mesin pencari); Crossref menulis Rahardjo dan Anita. PDF tidak dapat dibuka langsung |
| Damanik et al. (2026) | Tetap | PDF mencantumkan Damanik pertama |
| Aditia et al. (2023) | DOI 10.24014/rmsi.v9i2.23693 diganti alamat artikel `ejournal.uin-suska.ac.id/index.php/RMSI/article/view/23693` (28 Nov 2026) | doi.org: handle tidak ditemukan (responseCode 100); halaman jurnal masih mencantumkan DOI tersebut |
| Klaim Iswanto & Mulyono, Damanik, Aditia | Kalimat disesuaikan dengan isi artikel | PDF |
