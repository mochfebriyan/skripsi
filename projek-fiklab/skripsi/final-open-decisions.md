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

**Untuk disampaikan ke Febriyan (tidak diubah di branch-nya):** daftar pustaka proposal Febriyan menulis "Setyoko, A., Rahardjo, T., & Anita, N. F. (2024)". Nama penulis menurut halaman jurnal JITK 10(1) adalah Aria Setyoko, Teguh Raharjo, dan Anita Nur Fitriani, sehingga entrinya menjadi "Setyoko, A., Raharjo, T., & Fitriani, A. N. (2024)". **Dikoreksi 22 Desember 2026:** catatan ini keliru; Crossref, OpenAlex, Semantic Scholar, dan ORCID penulis ketiga (0000-0003-0274-5068: Nur Anita) menulis Rahardjo dan Anita, N. F. Entri Febriyan yang benar; naskah Herrens sudah disamakan.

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
| Setyoko et al. (2024) | Tetap: Raharjo dan Fitriani (**dikoreksi 22 Des 2026 menjadi Rahardjo dan Anita, N. F.**, lihat "Verifikasi akhir") | Halaman pertama artikel (kutipan mesin pencari); Crossref menulis Rahardjo dan Anita. PDF tidak dapat dibuka langsung |
| Damanik et al. (2026) | Tetap | PDF mencantumkan Damanik pertama |
| Aditia et al. (2023) | DOI 10.24014/rmsi.v9i2.23693 diganti alamat artikel `ejournal.uin-suska.ac.id/index.php/RMSI/article/view/23693` (28 Nov 2026) | doi.org: handle tidak ditemukan (responseCode 100); halaman jurnal masih mencantumkan DOI tersebut |
| Klaim Iswanto & Mulyono, Damanik, Aditia | Kalimat disesuaikan dengan isi artikel | PDF |

### Pembaruan sitasi ke terbitan 2022 ke atas, 22 Desember 2026 (permintaan Herrens)

Sitasi sebelum 2022 diganti, kecuali standar yang dirujuk instrumen. Perubahan sudah masuk ke tab proposal dan tab DAFTAR PUSTAKA di Google Docs serta naskah repo; berkas Word/PDF belum dibangun ulang.

| Lama | Baru | Bukti |
|---|---|---|
| Gamma et al. (1994), *Template Method* (2.3, DCD) | Ayeva & Kasampalis (2024), *Mastering Python design patterns* (3rd ed.), Packt | Halaman Packt dan O'Reilly: pola Template ada di bab *behavioral patterns* |
| Brooke (1996), SUS 10 pernyataan, skala 1–5, skor 0–100 (2.4.3) | Wulansari, Faroqi & Suryanto (2023), J-TIT 10(2), 126–131, doi 10.25047/jtit.v10i2.328 | PDF: Tabel I (10 pernyataan), skala Likert 1–5, rumus × 2,5 |
| Bangor et al. (2008), ambang SUS 70 (2.4.3) | Wulansari et al. (2023) | PDF: Tabel II *acceptability ranges* (> 70 *Acceptable*) dan simpulan "acceptable jika memiliki skor SUS di atas 70". Ambang 70 dari revisi pembimbing kedua tetap |
| ISO/IEC 25010:2011 (pengantar Tabel 2.6) | ISO/IEC 25010:2023 (*Product quality model*) | Edisi 2023 menggantikan 2011; Tabel 2.6: Kegunaan → Kapabilitas interaksi, Portabilitas → Fleksibilitas |
| Iswanto & Mulyono (2021), kegiatan praktikum tumpang tindih (1.1) | Ramadan, Subagio & Fahrudin (2024), JATI 8(6), 11143–11151, doi 10.36040/jati.v8i6.11236 | Abstrak: dokumen dan jadwal kegiatan yang dikelola manual menyulitkan pencarian dokumen dan berpotensi bentrok. Kalimat 1.1 disesuaikan |
| BSN (2018), SNI ISO/IEC 17025:2017 | **Tetap** | Instrumen Monev dan klausul 6.4.4, 7.5.1, 8.6.2 mengacu ke edisi 2017; SNI ini terbit 2018. Edisi ISO/IEC 17025 yang lebih baru (dilaporkan 2025) belum diadopsi instrumen [VALIDASI] |
| BSN (2018) pada kalimat persyaratan manajemen 17025 (1.1) | BSN (2018) **ditambah** Subamia, Wahyuni & Pratami (2024), *Jurnal Pendidikan Kimia Undiksha* 8(1), doi 10.23887/jjpk.v8i1.70424 | Mengikuti pola Bab 1 Febriyan. Metadata dari Crossref/OpenAlex; abstrak: ISO/IEC 17025:2017 menuntut dokumen manajemen mutu laboratorium (8 klausul utama → 136 dokumen). Rincian "struktur organisasi, pengendalian dokumen, rekaman" tetap ditopang BSN. Rentang halaman tidak tersedia di metadata dan situs jurnal tidak dapat dibuka dari sini **[VALIDASI]**: salin dari Daftar Pustaka Febriyan atau PDF artikel |

## Audit fakta naskah proposal, 22 Desember 2026

Setiap klaim di Abstrak, Bab 1, dan 2.1 dicocokkan dengan sumbernya: Lampiran 2 (jawaban KaLab U1–U10, P1–P19), `bedah-dokumen-praktikum.md` (A1–A25), `analisis-data-*.md`, tab Analysis/Sheet1 Instrumen xlsx, dan halaman artikel yang disitasi. Perubahan diterapkan di Google Docs tab proposal, naskah repo, dan Word/PDF di Finder (cadangan: `cadangan/sebelum-fakta-22des`).

| Klaim lama | Masalah | Bukti | Diganti menjadi |
|---|---|---|---|
| "laporan tidak diperiksa (sebelum direkap)" di 1.2 butir 5, 2.1.2, Tabel 2.2 | Tidak ada sumber; D3 justru punya kolom Status TRUE/FALSE (18 FALSE) yang fungsinya belum diketahui | analisis-data-proses-18 A10 | Data laporan memuat laporan ganda dan durasi tidak valid; fungsi kolom Status belum diketahui |
| "penyesuaian jadwal diserahkan kepada asisten tanpa formulir" | Formulir disebut di POB, hanya tidak dilampirkan | bedah-dokumen A7 | "dengan formulir yang disebut tetapi tidak dilampirkan" |
| "rubriknya belum ada" (1.2 butir 6, Tabel 2.2) | Hanya tidak ditemukan di dokumen lab; rubrik bisa ada di dosen | 2.1.1 "Dokumen nyata tidak ditemukan untuk … rubrik" | "tidak ditemukan pada dokumen laboratorium" |
| "hasilnya belum ditindaklanjuti" (1.2 butir 7); "tidak tersedia" (abstrak) | Tidak ditemukan ≠ tidak ada | bedah-dokumen A24 | "tidak ditemukan" |
| "bahan tidak diperiksa sebelum sesi dan penggantiannya tidak tercatat" (1.2 butir 4) | Yang terbukti hanya ketiadaan rekaman | bedah-dokumen A14 | "tidak memiliki rekaman pemeriksaan … maupun rekaman penggantian" |
| Khair: "sistem dibangun terpisah per unit menghasilkan data ganda" | Abstrak: subsistem belum terintegrasi → duplikasi dan data tidak sinkron | halaman artikel | Disesuaikan dengan abstrak |
| Warsono: "baru menemukan bentrok pada rapat persiapan" | Abstrak: tanpa rujukan waktu nyata, banyak penyesuaian jadwal karena bentrok | halaman artikel | Disesuaikan |
| Damanik: "administrasi manual mengurangi akurasi data" | Abstrak: administrasi manual diminimalkan sehingga akurasi meningkat | halaman artikel | Disesuaikan |
| Cahyaningrum: "survei diperlukan untuk …" | Abstrak: mengukur kepuasan dan mengetahui atribut ketidakpuasan | halaman artikel | Disesuaikan |
| Nurrohmah: alasan memilih Odoo | Abstrak: Odoo salah satu ERP open source yang dapat menampung rekomendasi; kustomisasi | halaman artikel | "ERP open source yang dapat dikustomisasi sesuai kebutuhan" |
| Hidayati: "M-Room untuk pemesanan ruang" | Fokus artikel penjadwalan terpadu | halaman artikel | "sistem penjadwalan laboratorium terpadu M-Room" |
| Wijaya: "berbasis SNI 17025" | Abstrak: "adheres to the principles" | halaman artikel | "mengikuti prinsip" |
| Setyoko: definisi Water-Scrum-Fall tiga tahap | Abstrak hanya: waterfall untuk perencanaan, iterasi Scrum | abstrak Crossref | Definisi disesuaikan; tahapan penelitian ditulis sebagai pilihan penulis |

Lanjutan (keputusan Herrens, 22 Des 2026: "ikutin aja sesuai bukti yang ada"):

- **Jadwal:** "jadwal kelas dari fakultas", "tim jadwal (fakultas)", dan "sampaikan bentrok ke fakultas" tidak bersumber. Diganti mengikuti wawancara P2 ("Jadwal bersumber dari jadwal akademik/prodi … konflik diklarifikasi dengan prodi/dosen") dan POB langkah 6 (tabel jadwal kelas ada di luar lab): "jadwal kelas yang disusun di luar laboratorium", "bersumber dari jadwal akademik atau prodi", "laboran mengklarifikasinya dengan prodi atau dosen". Lajur Gambar 2.3 (A1) menjadi "Prodi/Akademik" dan tugas "Klarifikasi bentrok dengan prodi" (`tools/drawio/praktikum/activity_state.py`; catatan SSD dan use case ikut disesuaikan).
- **LeADS/SIMPEL:** klaim kondisi saat ini kini mengikuti KaLab: nilai resmi di sistem akademik atau LMS (P14), LeADS termasuk sistem akademik yang dipakai (U7). "Presensi rinci di SIMPEL" dihapus karena tidak bersumber; field rancangan menjadi "tautan presensi". Penyebutan SIAKAD, LeADS, dan SIMPEL pada batasan integrasi tetap, karena ketiganya disebut KaLab (U7).
- Gambar 2.3 sudah diganti di Word/PDF dan di Google Docs (`act1-v15` di folder sisipan Drive).

Masih bersumber dari keterangan Herrens (14 Nov 2026), belum disebut di 2.1.1: modul diunggah ulang asisten (A10) dan pertemuan 8/16 = UTS/UAS (A11a).

## Verifikasi akhir sumber, 22 Desember 2026

Lima hal yang sebelumnya belum terbukti penuh, dicek ulang ke sumber:

| Hal | Hasil | Sumber | Tindakan |
|---|---|---|---|
| Nama penulis Setyoko et al. (2024) | Rahardjo, T., & Anita, N. F.; halaman 124–131 | Crossref, OpenAlex (raw: "Teguh Rahardjo", "Nur Fitriani Anita"), Semantic Scholar ("N. Anita"), ORCID 0000-0003-0274-5068 (Nur Anita). Halaman jurnal menolak akses (403) | Entri diganti di Docs, Word/PDF, naskah repo. Sitasi dalam teks tetap "Setyoko et al." |
| Tahun Nurrohmah & Wiratama | **2022** dipertahankan | PDF artikel halaman 77: "Vol. 13, No. 2 \| December 2022"; label terbitan di situs jurnal "Vol. 13 No. 2 (2022)". Tanggal unggah daring 31 Jan 2023 dan "How to Cite" jurnal menulis 2023 | Tidak diubah; Febriyan memakai 2023 (keduanya punya dasar; APA mengikuti tahun terbitan) |
| Halaman Subamia et al. (2024) | Tidak tersedia | Crossref dan OpenAlex: halaman kosong; halaman jurnal 403. Entri Febriyan juga tanpa halaman | Dibiarkan tanpa halaman (tidak dikarang) |
| Penulis ketiga Subamia | "Pratami, P. L." dipertahankan | Crossref (deposit penerbit): Putu Lilik Pratami. OpenAlex menampilkan "Putu Lilik Pratami Kristiyanti" sebagai nama profil, tetapi nama mentahnya "Putu Lilik Pratami" | Tidak diubah |
| Skor SUS Anandar (2026) 81,88 | Terbukti | Abstrak repositori UPNVJ eprint 51635: "System Usability Scale (SUS) yielded a score of 81.88" | Tidak diubah |
| Modul diunggah ulang asisten | Terbukti dari data | D3 laporan sesi: 1.062 tautan unik dari 1.064 laporan (bedah dokumen A10, analisis PKG-15 A9) | Tidak diubah |
| Pertemuan 8 = UTS, 16 = UAS | Terbukti dari dokumen | D2 Sheet Alokasi: kolom "Pertemuan 1–7, UTS, 9–15, UAS" (bedah dokumen baris pemetaan field; analisis PKG-15 A1) | Sumber AB-PRK-02 ditambah D2 |
| Subjudul Wazlawick (2024) | "Modeling with BPMN, OCL, IFML, and Python" | Halaman toko Elsevier, Open Library ISBN 9780443137396 | Tidak diubah. Proposal Febriyan menulis "Agile Modeling" (kemungkinan dari 00_INDEX_README knowledge pack): untuk disampaikan ke Febriyan |

