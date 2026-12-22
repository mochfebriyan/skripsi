# Brief Modul Pelaksanaan Praktikum

14 November 2026 · Herrens · PKG-15, 16, 17, 18, 19, 20 · Bagian dari proyek LabFIK Compliance (lihat [brief-seluruh-projek.md](brief-seluruh-projek.md))

**Status: DRAF.** Hasil Langkah 0 dan 1 (prasyarat dan cakupan rancangan), diperbarui sampai Langkah 10 (16 Nov 2026). Bahan Bab I dan 2.2. Belum dikonfirmasi ke Pak Widi dan KaLab. Audit lintas-branch 16 Nov 2026: [audit-praktikum.md](../rancangan/audit-praktikum.md). **Diperbarui 20 Nov 2026** setelah lembar wawancara KaLab ([rekonsiliasi](../analisis/rekonsiliasi-wawancara-kalab-praktikum.md)); status final lembar itu masih ditanyakan (OD-01 di [final-open-decisions.md](../skripsi/final-open-decisions.md)).

## Ringkasan

- **Modul:** Pelaksanaan Praktikum (rencana nama addon Odoo: `labfik_praktikum`).
- **Indikator:** 6 dari 21 indikator proyek, satu package per indikator. Semuanya masuk lingkup (keputusan Herrens, 14 Nov 2026).
  - PKG-15 Persiapan 15 (jadwal dan modul)
  - PKG-16 Persiapan 16 (kesiapan alat dan *software*)
  - PKG-17 Persiapan 17 (bahan praktikum)
  - PKG-18 Proses 18 (sesi terlaksana)
  - PKG-19 Evaluasi 19 (penilaian individual praktikan)
  - PKG-20 Evaluasi 20 (kepuasan pengguna)
- **Peran di Core:** modul ini **membangkitkan Sesi**, satu-satunya transaksi di `labfik_core`, yang dipakai juga oleh PKG-04 (SDM) dan PKG-08 (kelompok Aset). Karena itu PKG-15 adalah hulu modul ini dan sebagian modul lain.
- **Benang merah:** setiap sesi praktikum bisa ditelusuri dari **rencana → kesiapan → pelaksanaan → penilaian**, direkam saat terjadi oleh orang yang bertugas, bukan dikumpulkan menjelang monev atau untuk keperluan honor saja.
- **Status:** keenam package sudah dianalisis (Langkah 0) dan rancangan TO-BE sudah sampai Langkah 10 (design class diagram, 16 Nov 2026), lalu disesuaikan dengan jawaban wawancara KaLab (20 Nov 2026). Belum ada kode. Jawaban wawancara sebagian besar berupa **arahan tata kelola yang dianjurkan**, bukan uraian praktik saat ini (Panduan Validasi di lembar wawancara); kondisi *as-is* tetap bersumber dari studi dokumen.
- **Usulan judul (draf, perlu persetujuan Pak Widi):** Kustomisasi Modul Odoo untuk Pengelolaan Pelaksanaan Praktikum Berbasis Instrumen Monev Laboratorium (Studi Kasus: Laboratorium FIK UPN "Veteran" Jakarta) **[KONFIRMASI]**
- **Judul yang dipakai naskah sejak 25 November 2026 (usulan, perlu persetujuan Pak Widi):** Pengembangan Modul Odoo untuk Pelaksanaan Praktikum Berbasis Instrumen Monev pada Laboratorium FIK UPN "Veteran" Jakarta (13 kata dan tiga baris, sesuai batas template, sepola dengan judul Febriyan).

## Indikator yang dipegang

| Package | Bunyi singkat | PJ | Jenis skor · unit | Level cakupan | Kompleksitas | Analisis |
|---|---|---|---|---|---|---|
| **PKG-15** Persiapan 15 | Jadwal penggunaan lab dan modul praktikum tersedia sebelum setiap kegiatan | KaLab; dosen pengampu | Persentase · sesi rencana | Otomatis | 7 | [analisis-data-persiapan-15.md](../analisis/analisis-data-persiapan-15.md) |
| **PKG-16** Persiapan 16 | Alat, *software*, dan utilitas dinyatakan siap sebelum setiap sesi | PLP/laboran; dosen | Persentase · sesi dilaksanakan | Otomatis | 3 | [analisis-data-persiapan-16.md](../analisis/analisis-data-persiapan-16.md) |
| **PKG-17** Persiapan 17 | Bahan tersedia dalam jumlah, mutu, dan kondisi sesuai sebelum sesi (**bersyarat**) | PLP/laboran | Persentase · sesi berbahan | Otomatis | 5 | [analisis-data-persiapan-17.md](../analisis/analisis-data-persiapan-17.md) |
| **PKG-18** Proses 18 | Sesi terlaksana sesuai jadwal, modul, dan waktu | Dosen; KaLab | Persentase · sesi rencana (terlaksana = jurnal diverifikasi dosen kelas) | Otomatis | 6 | [analisis-data-proses-18.md](../analisis/analisis-data-proses-18.md) |
| **PKG-19** Evaluasi 19 | Praktikan dinilai individual dengan rubrik dan bukti unjuk kerja sesuai CPMK | Dosen; asisten | Persentase · praktikan per kelas | Bukti tertaut (tautan LeADS per kelas); rekap kelengkapan per kelas sebagai Pelengkap (tanpa nilai individu, wawancara P15) | 5 | [analisis-data-evaluasi-19.md](../analisis/analisis-data-evaluasi-19.md) |
| **PKG-20** Evaluasi 20 | Kepuasan pengguna diukur, dianalisis, dan dipakai untuk perbaikan | KaLab; GKM | **Kriteria K1–K4** · paket per periode | Semi-otomatis | 5 | [analisis-data-evaluasi-20.md](../analisis/analisis-data-evaluasi-20.md) |

Acuan ISO/IEC 17025 yang dirujuk instrumen: 6.4.4 (PKG-16), 6.4 dan 6.6 (PKG-17), 8.6.2 (PKG-20). Acuan pendukung dari analisis: 7.2.1 dan 8.3 (modul), 7.5.1 (rekaman sesi).

**Bukan lingkup modul ini:** baris instrumen lain yang juga bernomor Evaluasi 19, "Ketercapaian CPMK praktikum dianalisis untuk seluruh mata kuliah" (PJ Dosen, Koor Prodi, GKM).

## Pola bersama di dalam modul

Keenam package bertumpu pada **dua objek** dan **satu cara menumpang**, sehingga jumlah tabel baru kecil: 9 transaksi milik modul (PKG-15: 3, PKG-16: 1, PKG-18: 2, PKG-19: 1, PKG-20: 2, salah satunya perluasan `survey.survey`) ditambah tabel anak dan satu log riwayat jurnal (20 Nov 2026), 0 master lokal (rincian di [design-class-praktikum.md](../rancangan/design-class-praktikum.md) bagian 2).

| Pola | Dipakai oleh | Isi |
|---|---|---|
| **A. Sesi sebagai tulang punggung** | 15, 16, 17, 18 | Sesi bertanggal (Core) dibangkitkan PKG-15, diperiksa kesiapannya (16, 17), dilaporkan pelaksanaannya (18). Indikator 15, 16, 17, dan 18 adalah **persentase sesi** |
| **B. Versi Modul sebagai daftar kebutuhan** | 15, 16, 17, 19 | Dosen koordinator MK menerbitkan modul berversi (penerbitan = persetujuan modul, tanpa berkas bertanda tangan; wawancara P4–P5) yang memuat berkas modul, **daftar *software***, **daftar bahan per pertemuan**, dan **rubrik**. Pemeriksaan dan penilaian merujuk ke daftar ini, bukan ke master baru |
| **C. Menumpang sebagai tabel anak** | 17 → 16 | Bahan menjadi kategori butir di Pemeriksaan Kesiapan (16). Satu package = satu indikator tetap terpenuhi tanpa tabel sendiri. PKG-19 **tidak** lagi menumpang di Jurnal Sesi: sejak keputusan 14 Nov 2026 penilaian dicatat per kelas (Penilaian Kelas, tautan LeADS) |
| **D. Paket bertangga K1–K4** | 20 | Survei (addon `survey` Odoo) + Evaluasi Survei dengan Rencana Tindak Lanjut, memakai `labfik.criteria.mixin` dari Core |

```
PKG-15 ─ bangkitkan Sesi (Core) + terbitkan Versi Modul (software, bahan, rubrik)
   │
   ├─▶ PKG-16 Pemeriksaan Kesiapan per sesi ◀── PKG-17 butir "bahan"
   │        └─ keputusan tunda ─▶ Perubahan Sesi (PKG-18)
   │
   └─▶ PKG-18 Jurnal Sesi + Perubahan Sesi
PKG-19 Penilaian Kelas: tautan LeADS per kelas (+ rekap kelengkapan per kelas) ── rubrik dari Versi Modul (PKG-15)
PKG-20 Survei + Evaluasi Survei (berdiri sendiri, hanya Core)
```

## Kondisi saat ini (ringkas)

Rincian lengkap (22 temuan, pelaku, dan bedah per bagian dokumen) ada di [studi dokumen](../analisis/bedah-dokumen-praktikum.md).

**Rumusan *as-is* ringkas:** LabFIK sudah punya prosedur praktikum dan lebih dari seribu laporan pelaksanaan, tetapi rekaman itu dibuat untuk honor asisten, bukan sebagai bukti mutu. Jadwal tidak bertanggal, modul tidak berversi, kesiapan dinilai asisten sesudah sesi, perubahan sesi tidak tercatat, kelas tanpa asisten tidak terekam, bukti penilaian dan kepuasan tidak ada di lab, dan prosedurnya belum disahkan.

Sumber: POB Manajemen Praktikum dan Asistensi FIK 2025 (nyata, belum disahkan), sheet "Alokasi Pertemuan Asisten Praktikum", dan Google Form "Pelaksanaan Asistensi Praktikum" (1.147 laporan, 4 periode; diolah 14 Nov 2026, hanya angka agregat). Paket dokumen praktikum 2026 dan Paket Dokumen Monev di Drive LabFIK adalah **draf** (kemungkinan GPT) dan hanya dipakai sebagai contoh format.

| Area | Kondisi | Rujukan |
|---|---|---|
| Jadwal | Tidak ada sesi bertanggal: kolom hari dan jam kosong di seluruh 222 baris kelas (3 periode); tidak ada kolom ruang dan jumlah mahasiswa | PKG-15 A1, A10 |
| Modul | Diunggah ulang asisten di setiap laporan (1.062 berkas unik dari 1.064 laporan), tanpa versi, sesudah sesi | PKG-15 A9 |
| Pemakaian lab lain dan konflik | Tidak diatur di dokumen nyata; 24 tumpang tindih ruang di laporan akibat salah isi jam | PKG-15 A5, A11 |
| Kesiapan | Dicatat asisten, bukan laboran; 104 laporan "Siap" mencatat kendala; 11 sesi "Belum Siap" tetap berjalan | PKG-16 A3 |
| Bahan | Hampir tidak ada; jejak hanya sesi *crimping* kabel LAN dan kemungkinan praktikum IoT | PKG-17 A2, A3 |
| Pelaksanaan | Pencatatan dibuat untuk honor asisten; kelas tanpa asisten (42–56%) tidak punya rekaman; cakupan laporan sesi berasisten 64–75%; laporan ganda, durasi tidak valid (13%), keterlambatan sampai >30 hari; tidak ada presensi laboran; perubahan sesi tidak tercatat | PKG-18 A1–A9 |
| Penilaian | Dikerjakan dosen di LeADS; lab tidak memegang data penilaian; rubrik, remediasi, dan moderasi belum diatur | PKG-19 A1–A5 |
| Kepuasan | Kuesioner ada di POB, tetapi tidak ditemukan data respons; butir belum mencakup keselamatan dan akses | PKG-20 A1–A5 |

Wawancara KaLab (sheet "Wawancara FIKLAB Compliance", bagian Pelaksanaan Praktikum P1–P19) **sudah terisi** per 20 Nov 2026 ([docs/Wawancara_FIKLAB_Compliance_draft_terisi.xlsx](../docs/Wawancara_FIKLAB_Compliance_draft_terisi.xlsx); nama berkas masih "draft", OD-01). Menurut Panduan Validasi lembar itu, fakta hanya yang bersumber dari situs FIK; jawaban berisi alur atau rekomendasi adalah usulan tata kelola. Temuan tambahan: A23 (formulir peminjaman ruang publik di situs FIK), A24 (Survei Layanan Laboratorium publik di situs FIK), A25 (sifat jawaban wawancara) di [studi dokumen](../analisis/bedah-dokumen-praktikum.md).

## Lingkup kebutuhan

| Area | Yang harus bisa dibuktikan sistem |
|---|---|
| Jadwal dan modul (PKG-15) | Sesi bertanggal dibangkitkan dari kelas × pola mingguan; penetapan dan publikasi jadwal per periode; pemakaian lab di luar praktikum dengan persetujuan; cek konflik ruang dan kapasitas; versi modul berlaku sebelum sesi; jadwal terpadu dan rekaman konflik |
| Kesiapan (PKG-16, 17) | Pemeriksaan kesiapan oleh laboran sebelum sesi, dengan butir per kategori (PC, *software* sesuai modul, jaringan, listrik, proyektor, bahan bila ada), keputusan siap/tunda, dan substitusi bahan yang disetujui |
| Pelaksanaan (PKG-18) | Satu jurnal per sesi berisi jam aktual, modul yang dipakai, presensi petugas, jumlah praktikan hadir, *log book*; verifikasi jurnal oleh dosen kelas (dikembalikan dengan alasan bila tidak sesuai); perubahan sesi dengan persetujuan dan sesi pengganti |
| Penilaian (PKG-19) | Tautan penilaian LeADS per kelas dan rubrik dari modul (Inti); rekap kelengkapan penilaian per kelas (berkas + jumlah praktikan dinilai lengkap), tanpa menyalin nilai individu (Pelengkap; wawancara P15) |
| Kepuasan (PKG-20) | Survei per periode yang ditetapkan (populasi, target respons, enam aspek), respons anonim, rekap per aspek, evaluasi dan rencana tindak lanjut, perbandingan antarperiode |
| Status monev | Persentase PKG-15–19 beserta daftar unit yang tidak memenuhi; kriteria tertinggi K1–K4 PKG-20 |

## Arahan pembimbing dan keputusan (Langkah 1)

Rangkuman keputusan yang sudah tercatat di dokumen modul ini dan kontrak Core. Ditambahkan saat audit 16 Nov 2026 supaya keputusan tidak tersebar; isinya tidak baru.

| Tanggal | Sumber | Keputusan |
|---|---|---|
| Nov 2026 | Pak Widi (bimbingan bersama, CLAUDE.md bagian 1) | Prioritaskan rancangan TO-BE; UML yang cocok dengan Odoo; class dirancang dengan *inheritance*; observasi *as-is* boleh dari studi dokumen dan ISO |
| 14 Nov 2026 | Herrens | Keenam PKG (15–20) masuk lingkup. Sesi, Mata Kuliah, Kelas di `labfik_core`, Sesi tanpa `op.session`. Asisten = `hr.employee` berjabatan Asisten Praktikum |
| 14 Nov 2026 | Herrens | Jadwal disusun tim jadwal fakultas (pola mingguan per kelas), diimpor laboran; pertemuan 8 dan 16 tetap dibangkitkan sebagai UTS/UAS; jadwal periode **harus ditandatangani** (pengesahan Tata Kelola) |
| 14 Nov 2026 | Herrens | Pemakaian lab dan perubahan sesi disetujui **KaLab**. Versi modul diterbitkan dosen tanpa pengesahan; praktikan mengakses modul lewat LeADS |
| 14 Nov 2026 | Herrens | PKG-19 dibuktikan lewat tautan LeADS per kelas (impor nilai = Pelengkap). PKG-20 memakai addon `survey`. RTL tetap di modul Praktikum |
| 15 Nov 2026 | Febriyan (pemilik Core), [kontrak-core.md](../rancangan/kontrak-core.md) bagian 6 | I-1 `labfik.sesi.state` 3 nilai; I-3 `kapasitas` ruang disetujui; I-4 wewenang hanya `mengesahkan` + `selection_add` jenis dokumen; I-5 grup dosen dan asisten di `labfik_praktikum`; I-7 `labfik_praktikum` depends `labfik_sdm`; I-8 presensi petugas `hr.employee`; I-9 pihak eksternal bukan aktor |
| 16 Nov 2026 | Herrens | Pengguna lab di luar praktikum tidak punya akun Odoo; pengajuannya dicatat laboran. Pemetaan 6 status Sesi lama ke 3 status (I-1) diterima |
| 19 Nov 2026 | Kelompok | *Sequence diagram* tidak dipakai di naskah; SSD tetap bahan kerja |
| 20 Nov 2026 | Wawancara KaLab ([rekonsiliasi](../analisis/rekonsiliasi-wawancara-kalab-praktikum.md)) | Jurnal diverifikasi dosen kelas, dikembalikan dengan alasan bila tidak sesuai, tidak dihapus; Sesi `terlaksana` saat diverifikasi (R2). Nilai individu tidak disalin: impor nilai dihapus, diganti rekap kelengkapan per kelas (R3). Modul disahkan dosen/koordinator MK lewat penerbitan + catatan revisi (R4). Pemeriksaan kesiapan per sesi dikonfirmasi (R5); PKG-17 N/A bila tanpa bahan (R6). Pemakaian lab mencatat jumlah peserta dan kebutuhan fasilitas (R8). Responden survei + pengguna ruang (R11). Admin/sekretariat memakai peran Laboran [KONFIRMASI kelompok] (R12) |
| 27 Nov 2026 | Pembimbing kedua (lewat ringkasan revisi proposal Febriyan; tindak lanjut di tab "Ringkasan Revisi" Google Docs) | Wawancara KaLab ditulis sebagai wawancara terstruktur tertulis: pertanyaan diserahkan 5 Nov 2026, dijawab lewat Google Sheets, diterima 19 Nov 2026 (dikonfirmasi Herrens). Kondisi saat ini hanya dari studi dokumen; wawancara untuk kendala yang mungkin muncul (P1, P18), batasan (U10, P19), dan arahan TO-BE. `labfik_core` **dimiliki bersama**: model dibangun modul yang pertama membutuhkannya, isi lintas modul ditetapkan di kontrak antarmuka bersama, modul lain hanya menambah *field* lewat `_inherit` di *addon*-nya, perubahan kontrak disetujui seluruh pemakai (menggantikan rumusan "pemilik Core" pada baris 15 Nov). Proposal ditambah kontribusi, Tabel 2.14 Kriteria Keberhasilan (SUS ≥ 70, Bangor et al., 2008), dan rencana cadangan ketergantungan modul lain |

## Cakupan rancangan (Langkah 1)

Tabel ini menjadi batas rancangan Langkah 4–10 **[USULAN PENULIS; KONFIRMASI Pak Widi]**. Prinsipnya mengikuti CLAUDE.md bagian 1: lantai ditentukan instrumen, langit-langit ditentukan kejelasan.

| Area | Inti (W) | Pelengkap (O) |
|---|---|---|
| PKG-15 | Bangkitkan Sesi; penetapan jadwal (disahkan, bertanda tangan); rencana pemakaian lab + persetujuan; versi modul (berkas, *software*, bahan, rubrik); cek konflik dan kapasitas; jadwal terpadu dan rekaman konflik (bukti 1 dan 5 instrumen); persentase | Impor kelas dari sheet alokasi |
| PKG-16, 17 | Pemeriksaan kesiapan per sesi dengan butir dan keputusan; butir bahan dengan substitusi; persentase | Rekap kesiapan per ruang |
| PKG-18 | Jurnal sesi (presensi petugas, jumlah hadir, *log book*); verifikasi jurnal oleh dosen kelas; perubahan sesi + sesi pengganti; persentase | Rekap keterlaksanaan per kelas; peringatan keterlambatan pengisian |
| PKG-19 | Tautan penilaian LeADS per kelas; rubrik di modul; persentase kelas berbukti | Rekap kelengkapan per kelas (berkas + jumlah praktikan dinilai lengkap; persentase indikatif). Impor nilai dihapus 20 Nov 2026 |
| PKG-20 | Survei (*extend* `survey`) dengan aspek, populasi, target; evaluasi + RTL; status K1–K4 | Perbandingan antarperiode dalam bentuk grafik |

Yang **tidak dirancang** tercantum di batasan masalah.

## Kontrak dengan modul lain

**Yang disediakan modul ini:**

| Data | Dipakai oleh | Catatan |
|---|---|---|
| **Sesi** (dibangkitkan dan dipublikasikan) | PKG-04 (SDM), PKG-08 (kelompok Aset), 16, 17, 18, 19 | Model `labfik.sesi` di `labfik_core`, tidak mewarisi `op.session` (keputusan 14 Nov 2026) |
| Isi Mata Kuliah dan Kelas (impor dari alokasi, jumlah mahasiswa) | Semua pemakai Kelas | Model di Core; modul ini yang pertama mengisinya |
| Presensi petugas per sesi (Jurnal Sesi) | Dipakai di modul ini sendiri | Pencocokan dengan penugasan SDM dilakukan **di Praktikum** (KF-PRK-51), bukan di SDM, karena `labfik_sdm` tidak boleh bergantung ke `labfik_praktikum` (kontrak Core I-7) |
| `labfik.sesi.state` (`terjadwal`, `terlaksana`, `batal`) | PKG-04 (SDM: penyebut = Sesi `terlaksana`), PKG-08 | Field Core, diisi hanya oleh Praktikum. Sejak 20 Nov 2026 `terlaksana` diisi saat jurnal **diverifikasi** dosen kelas, bukan saat dikirim; nilai dan arti status tidak berubah, hanya waktunya bisa lebih lambat (diberitahukan ke Zahir). Atribut hitung (`is_terpublikasi`, `is_ditunda`, `is_terlewat`) ada di `labfik_praktikum`, jadi **tidak** terbaca oleh SDM [KONFIRMASI Febriyan] |

**Yang dipakai modul ini:**

| Data | Dari | Sifat | Bila tidak ada |
|---|---|---|---|
| Periode, Ruang Lab, Mata Kuliah, Kelas, Personel, Jabatan | Core | Wajib | — |
| `labfik.criteria.mixin` | Core | Wajib (PKG-20) | — |
| ~~`labfik.controlled.mixin`~~ | Core | **Tidak dipakai** (dihapus dari kontrak Core, 14 Nov 2026) | Nomor versi sebagai field biasa di Versi Modul |
| `labfik.approval.mixin` + `labfik.approval.log` | Core | Wajib (Penetapan Jadwal; jadwal harus ditandatangani) | — |
| `labfik.evidence.mixin` | Core | Wajib (Pemeriksaan Kesiapan, Jurnal Sesi, Evaluasi Survei) | — |
| Addon `survey` | Odoo 17 CE (LGPL-3) | Wajib (PKG-20, keputusan 14 Nov 2026) | Google Form + impor |
| Penugasan petugas per sesi | PKG-04 (SDM) | Addon wajib (`labfik_praktikum` depends `labfik_sdm`, kontrak Core I-7); datanya opsional | Presensi petugas tetap dicatat; tanpa penugasan, pencocokan (KF-PRK-51) tidak menampilkan apa pun |
| Master Bahan `labfik.bahan` | Core C-13 (usulan kelompok Aset & Safety) | Dipakai daftar bahan Versi Modul dan substitusi | Bila tidak disetujui masuk Core, kembali ke nama dan satuan sebagai teks **[KONFIRMASI kelompok]** |
| Master Alat `labfik.alat` + `check_ketersediaan_sesi(sesi)` | Core C-10 (usulan kelompok Aset) | Opsional, **hanya dibaca** (Pelengkap, KF-PRK-52): peringatan alat tidak tersedia dan isian awal jumlah PC berfungsi di Pemeriksaan Kesiapan | Laboran mengisi jumlah stasiun kerja berfungsi sendiri, tanpa peringatan |
| Status kalibrasi alat | PKG-05 (kelompok Aset) | Opsional | Dianggap tidak berlaku untuk lab komputer |
| Kartu stok bahan | PKG-07 (kelompok Aset) | Opsional | Jumlah tersedia dicatat saat pemeriksaan |

### Kontrak Core (Langkah 3)

14 November 2026 · Herrens. Aturan CLAUDE.md Langkah 3: pakai master dan *mixin* yang sudah dirancang di Tata Kelola (tag `rancangan-tatkel-v1`, dengan penyesuaian CLAUDE.md bagian 6: Personel = `hr.employee`, Jabatan = `hr.job`, pengesahan tanpa tahap pemeriksaan). Bila butuh perubahan, **diusulkan ke pemiliknya**, tidak dibuat versi sendiri. Nama field di bawah masih **[USULAN PENULIS]**, ditetapkan di Langkah 10.

**a. Yang dipakai apa adanya**

| Model / *mixin* Core | Dipakai untuk | PKG |
|---|---|---|
| Personel (`hr.employee` diperluas) | Dosen, laboran, teknisi, asisten: pengisi jurnal, petugas hadir, pemeriksa kesiapan, penyusun modul, penyetuju, PIC RTL. **Praktikan tidak dicatat sebagai Personel** | 15–20 |
| Jabatan (`hr.job` diperluas) + `cari_pemegang_berwenang(tindakan, jenis)` | Jabatan yang dipakai: Kepala Laboratorium, Laboran/PLP, Teknisi, Dosen, **Asisten Praktikum**. Untuk menentukan siapa boleh mengesahkan jadwal, menyetujui pemakaian lab dan perubahan sesi, menetapkan survei, dan mengisi jurnal | 15, 18, 20 |
| ~~`labfik.controlled.mixin`~~ | `labfik.controlled.mixin` tidak dipakai lagi (keputusan Febriyan di `main`, 14 Nov 2026); nomor versi Versi Modul menjadi field biasa | 15 |
| `labfik.approval.mixin` + `labfik.approval.log` (ajukan → kembalikan / unggah PDF bertanda tangan → sahkan → cabut; cek wewenang; riwayat) | Penetapan Jadwal: **jadwal harus ditandatangani** (keputusan Herrens, 14 Nov 2026). Tanggal publikasi = tanggal sah {related}; Sesi periode itu terbaca terpublikasi lewat `is_terpublikasi` {compute}. *Hook* `_setelah_disahkan()` **tidak diisi** (DCD bagian 4.3) | 15 |
| `labfik.evidence.mixin` (tanggal, pelapor, bukti, keterangan; rekaman tidak dihapus) | Pemeriksaan Kesiapan, Jurnal Sesi, Evaluasi Survei | 16, 18, 20 |
| `labfik.criteria.mixin` (`kriteria_tertinggi` {compute}, `get_kriteria(tanggal_acuan)`, `_cek_k1()`–`_cek_k4()` {abstract}; versi kontrak Core terbaru) | Perluasan `survey.survey` sebagai paket per periode | 20 |

**b. Yang tidak dipakai, dan alasannya**

| Model / *mixin* | Alasan |
|---|---|
| `labfik.approval.mixin` untuk Versi Modul, Survei, Rencana Pemakaian Lab, Perubahan Sesi | Modul cukup diterbitkan (keputusan 14 Nov 2026); survei cukup "ditetapkan"; pemakaian lab dan perubahan sesi cukup disetujui. Ketiganya memakai status sederhana + cek wewenang lewat Jabatan, tanpa berkas bertanda tangan |
| `labfik.period.mixin` | Tidak ada objek Praktikum yang "kedaluwarsa" berdasarkan periode; cukup `periode_id` biasa |
| Mahasiswa (Core, di pemetaan) | Tidak dipakai. Praktikan hanya dicatat sebagai jumlah (presensi, rekap kelengkapan); sejak 20 Nov 2026 tidak ada NIM di sistem |
| Butir pemeriksaan per unit `labfik.alat` (Core C-10) | Pemeriksaan kesiapan PKG-16 tetap per kategori di tingkat ruang (analisis PKG-16). Master Alat **dipakai secara baca saja** lewat `check_ketersediaan_sesi()` (Pelengkap, KF-PRK-52; keputusan Herrens 16 Nov 2026, mengikuti aturan pakai domain aset di kontrak Core), tetapi tidak dijadikan satu butir per unit karena tidak ada kriteria yang membutuhkannya dan laboran harus memeriksa puluhan PC per ruang. Field Alat lain (kalibrasi, BMN, lokasi simpan) tidak dipakai |

**c. Usulan perubahan ke Core (perlu disetujui pemiliknya)**

| Model | Usulan | Untuk | Kepada |
|---|---|---|---|
| `labfik.ruang` | Field `kode`, `name`, **`kapasitas`** (Integer). Isi awal 8 ruang: FIKLAB-201, 301–304, 401–403 | PKG-15 C3 (sesuai kapasitas); PKG-08 kelompok Aset juga memakainya | **Disetujui** (kontrak Core I-3, 15 Nov 2026). Isi awal 8 ruang **[VALIDASI KaLab]** |
| `labfik.periode` | Field `name`, `jenis` (semester / tahun anggaran), **`tanggal_mulai`, `tanggal_selesai`** | Batas pembagi PKG-15–19; sesi pengganti harus selesai sebelum periode ditutup (PKG-18) | **Sudah terpenuhi** oleh rancangan Core (kontrak Core C-6) |
| `labfik.jabatan.wewenang` | **Disetujui dengan penyesuaian** (kontrak Core I-4, 15 Nov 2026): tindakan tetap `mengesahkan` saja; Praktikum menambah `jenis_dokumen` lewat `selection_add`: `jadwal_praktikum`, `pemakaian_lab`, `perubahan_sesi`, `survei_kepuasan` | Cek wewenang PKG-15, 18, 20 | Febriyan (pemilik Jabatan) |
| Personel | Asisten (mahasiswa) dicatat sebagai `hr.employee` dengan Jabatan **Asisten Praktikum** (`hr.job`) — **diputuskan** (Herrens, 14 Nov 2026) dan dicatat di CLAUDE.md bagian 6. Alasannya: asisten perlu jabatan untuk cek wewenang dan syarat kompetensi (SDM), dan jabatan selalu menempel pada Personel. Pihak eksternal bukan Personel dan bukan aktor (kontrak Core I-9) | Presensi asisten, pengisi jurnal | Kelompok (diberi tahu) |

**d. Model Core yang diisi modul ini** (keputusan 14 Nov 2026; kontraknya ditulis di sini karena Praktikum yang paling hulu)

| Model | Field (garis besar) | Aturan |
|---|---|---|
| `labfik.mata.kuliah` [M] | `kode` «unique», `name`, `prodi`, `semester` | Kode MK sebagai kunci impor (nama MK tidak seragam antarperiode) |
| `labfik.kelas` [M] | `mata_kuliah_id`, `periode_id`, `name`, `jumlah_mahasiswa`, `dosen_koordinator_id`, `dosen_ids` | Unik per (MK, periode, nama kelas) |
| `labfik.sesi` [T] | `kelas_id`, `pertemuan_ke`, `jenis_pertemuan` (praktikum / UTS / UAS), `moda` (luring / daring), `tanggal`, `jam_mulai`, `jam_selesai`, `ruang_id`, `state` {`terjadwal`, `terlaksana`, `batal`} + atribut hitung `is_terpublikasi`, `is_ditunda`, `is_diganti`, `is_terlewat` (kontrak Core C-9, I-1), `sesi_asal_id` (bila pengganti) | Dibangkitkan hanya oleh PKG-15 (atau sebagai pengganti lewat Perubahan Sesi PKG-18). Satu Sesi asli per (kelas, pertemuan). Nama status ditetapkan di state machine (Langkah 5) |

**f. Keputusan modul (Herrens, 14 Nov 2026; tidak menunggu kelompok)**

| Hal | Keputusan | Alasan |
|---|---|---|
| Rencana Tindak Lanjut (PKG-20) | **Tetap di modul Praktikum** (`labfik.praktikum.evaluasi.rtl`, memakai `labfik.evidence.mixin`). Dicatat sebagai calon entitas bersama "Tindak Lanjut" untuk pengembangan berikutnya | Tidak perlu menunggu kesepakatan kelompok; pola tetap bisa dipindah ke Core nanti tanpa mengubah alur |
| Akun pengguna asisten, dosen, laboran | Memakai fitur bawaan Odoo: `hr.employee.user_id` → `res.users`, dengan grup akses per peran (`labfik_kalab`, `labfik_laboran`, `labfik_dosen`, `labfik_asisten`) dan *record rule* per kelas | Tanpa kode baru; hak akses tetap mengikuti jabatan (CLAUDE.md bagian 6) |

**e. Aturan pakai bersama untuk Sesi** **[USULAN PENULIS; KONFIRMASI kelompok]**
- Modul lain (SDM PKG-04, Aset PKG-08) **tidak menambah field** ke `labfik.sesi`. Mereka membuat modelnya sendiri yang merujuk `sesi_id` (misalnya penugasan petugas per sesi), sehingga `labfik_core` tidak bergantung pada modul mana pun.
- Hanya Praktikum yang mengubah status Sesi.
- Sesi yang sudah punya jurnal atau penugasan tidak boleh dihapus; perubahan jadwal dilakukan lewat Perubahan Sesi.

**Dampak ke rencana addon (diputuskan, kontrak Core I-7, 15 Nov 2026):** `labfik_praktikum` `depends: ['labfik_core', 'labfik_sdm', 'survey']`. Pencocokan penugasan petugas (SDM) dengan presensi di jurnal dilakukan di Praktikum (KF-PRK-51), sehingga Praktikum bergantung ke SDM, bukan sebaliknya. Addon jembatan ke Aset tidak diperlukan karena kaitan PKG-16/17 ke Aset opsional. Rangkuman lengkap kontrak Core ada di [kontrak-core.md](../rancangan/kontrak-core.md).

## Batasan masalah (usulan)

1. **Indikator:** PKG-15 s.d. 20. Baris "Ketercapaian CPMK praktikum dianalisis" (Evaluasi 19 yang lain) tidak dicakup.
2. **Tanpa integrasi** dengan SIAKAD, SIMPEL, LeADS, atau sistem penyusun jadwal kelas. Data kelas diimpor dari berkas; presensi rinci dan bukti penilaian berupa tautan.
3. **Data per praktikan tidak disimpan:** presensi praktikan berupa jumlah. Penilaian (PKG-19) berupa tautan LeADS per kelas dan rekap kelengkapan per kelas; nilai resmi tetap di sistem akademik/LeADS dan tidak disalin (wawancara P14–P15). Pemberitahuan perubahan sesi ke praktikan tetap lewat LeADS/kanal resmi.
4. **Tanpa master baru** untuk *software* dan bahan: *software* ditulis per Versi Modul; bahan merujuk master Bahan Core (`labfik.bahan`, C-13, usulan kelompok Aset & Safety **[KONFIRMASI kelompok]**; bila tidak disetujui, ditulis per modul sebagai teks). Master Alat dan stok adalah wilayah kelompok Aset.
5. **Rekap honor asisten** (tarif, rekening, pengajuan) tidak dirancang. Penggantian formulir asistensi dengan jurnal sesi butuh persetujuan unit berwenang (wawancara P13; OD-06).
6. **Tidak dirancang:** penjadwalan otomatis, kalender libur, pengingat (modul, jurnal, lisensi, survei), pemeriksaan per unit PC, register insiden (wawancara P7 menyebut tiket/log insiden; cukup dicatat sebagai kendala di jurnal dan butir kesiapan), saluran pengaduan tersendiri, alur remediasi, survei pelaksanaan asisten/EDOM, *snapshot* tren skor.
7. **PKG-17 bersyarat:** berlaku hanya untuk sesi yang modulnya mencantumkan bahan; N/A untuk periode tanpa sesi semacam itu.
8. **Skor:** persentase PKG-15–18 dihitung sistem; PKG-19 ditetapkan penilai dari LeADS (sistem menunjukkan kelas berbukti dan, bila ada rekap, persentase indikatif praktikan lengkap); PKG-20 hanya menunjukkan kriteria tertinggi yang lengkap secara data, skor akhir ditetapkan penilai.
9. **Platform:** Odoo 17 Community, tanpa OpenEduCat. Modul Rafika (`skripsi_rafika/`) hanya acuan.
10. **Data:** data uji fiktif. Data nyata (sheet alokasi dan formulir asistensi) hanya diolah menjadi angka agregat untuk observasi.
11. **Sistem adalah alat** pencatatan, pembuktian, dan pemantauan; tidak menjamin skor monev naik.

## Masalah → tujuan → fitur

| Masalah (1.2) | Tujuan (1.4) | Fitur |
|---|---|---|
| M1. Tidak ada jadwal sesi bertanggal yang ditetapkan sebelum semester; jam dan ruang diketik ulang asisten saat melapor, sehingga pembagi indikator tidak terbentuk dan konflik tidak terdeteksi (PKG-15 A1, A11) | T1. Jadwal sesi yang ditetapkan dan dipublikasikan sebelum sesi, dengan cek konflik dan kapasitas | Bangkitkan Sesi, penetapan jadwal, rencana pemakaian lab |
| M2. Modul tidak berversi dan tidak terbukti tersedia sebelum sesi (PKG-15 A9) | T2. Modul berversi yang terbit sebelum sesi dan menjadi acuan kebutuhan *software*, bahan, dan rubrik | Versi modul |
| M3. Kesiapan sarana dicatat asisten sesudah sesi, tidak konsisten, dan tanpa keputusan tunda (PKG-16 A3) | T3. Pemeriksaan kesiapan oleh laboran sebelum sesi dengan keputusan siap/tunda | Pemeriksaan kesiapan |
| M4. Pencatatan pelaksanaan dibuat untuk honor, sehingga kelas tanpa asisten tidak terekam dan kualitas rekaman rendah (PKG-18 A1–A9) | T4. Satu jurnal per sesi untuk semua kelas, diverifikasi dosen kelas, dengan presensi petugas dan perubahan sesi yang disetujui | Jurnal sesi, verifikasi jurnal, perubahan sesi |
| M5. Bukti penilaian individual dan kepuasan pengguna tidak ada di lab (PKG-19 A1–A2, PKG-20 A5) | T5. Bukti penilaian individual tertaut ke LeADS per kelas, dan survei kepuasan per periode beserta tindak lanjutnya | Penilaian kelas (tautan, rekap kelengkapan), survei, evaluasi survei |
| M6. Status indikator dicocokkan manual dari beberapa media dan tidak tertelusur ke bukti | T6. Status monev: persentase per indikator dan K1–K4 PKG-20, tertaut ke bukti | Status monev |

**Klaim kondisi** di M1–M6 bersumber dari dokumen dan data nyata. Lembar wawancara KaLab (20 Nov 2026) mendukung arah masalah (P18: data jadwal dari banyak pihak, pencatatan tersebar, bukti tidak dalam satu repositori) tetapi menyatakan daftar kendala aktual masih perlu divalidasi; Bab I mengutipnya sebagai hasil wawancara, bukan sebagai data kuantitatif **[KONFIRMASI]**.

## Risiko dan mitigasi

| Risiko | Mitigasi |
|---|---|
| Pengisi jurnal kelas tanpa asisten tidak mengisi; PKG-18 tidak terbukti untuk 42–56% kelas | Wawancara P10, P13, P19 (20 Nov 2026): diisi dosen yang mengajar atau petugas yang ditunjuk. Aktor abstrak Petugas Praktikum dipertahankan; bila dosen kelas sendiri yang mengirim, jurnal langsung terverifikasi sehingga tidak menambah langkah |
| Dosen kelas tidak sempat memverifikasi jurnal, sehingga Sesi lama tidak `terlaksana` | Daftar jurnal menunggu verifikasi di beranda dosen dan di status monev; tanpa pengingat otomatis (batasan 6) |
| Pemeriksaan kesiapan per sesi terlalu berat untuk laboran | Wawancara P6, P8: checklist singkat per sesi + pemeriksaan menyeluruh berkala. Rancangan tetap per sesi dengan butir ringkas per kategori |
| KaLab/penilai tidak bisa membuka *course* LeADS lewat tautan | Rekap kelengkapan per kelas (berkas) dilampirkan di Penilaian Kelas (wawancara P15) |
| Dosen tidak menerbitkan modul berversi atau rubrik | Mulai dari satu MK pilot; jalan pengganti berupa tautan berkas di jurnal |
| Modul ini hulu bagi SDM dan Aset (Sesi); keterlambatan menghambat modul lain | Sepakati model Sesi lebih dulu (sudah di Core); bangun fitur bangkitkan Sesi paling awal |
| Data nyata berisi data pribadi asisten | Hanya angka agregat yang dikutip; data uji fiktif; minta izin KaLab sebelum angka dikutip di proposal |
| Klaim kondisi saat ini tanpa konfirmasi | Lembar wawancara KaLab terlampir; jawaban normatif dibedakan dari fakta (rekonsiliasi bagian 1); laboran belum diwawancarai |

## Pertanyaan terbuka

**Untuk Pak Widi**
- [ ] Apakah judul di atas disetujui?
- [ ] Apakah PKG-19 boleh dibuktikan dengan tautan ke LeADS per kelas (persentase ditetapkan penilai), dengan rekap kelengkapan per kelas sebagai pelengkap? (impor nilai dihapus setelah wawancara P15)
- [ ] Apakah skor akhir PKG-20 (kriteria berurutan) boleh ditetapkan penilai, sementara sistem menunjukkan kriteria yang lengkap secara data?

**Untuk KaLab dan laboran (wawancara P1–P19, wajib sebagai lampiran)** — rinciannya di bagian 9 tiap analisis. Yang paling menentukan rancangan:
Dijawab di lembar wawancara 20 Nov 2026 (rincian di [rekonsiliasi](../analisis/rekonsiliasi-wawancara-kalab-praktikum.md)):
- [x] Sumber jadwal (P2): jadwal akademik/prodi; lab memetakan kelas ke ruang. Bentuk berkas dan waktu kirim belum disebut **[ASUMSI: impor berkas]**.
- [x] Pengisi catatan sesi termasuk kelas tanpa asisten (P10, P13): asisten atau dosen yang hadir; kelas tanpa asisten oleh dosen atau petugas yang ditunjuk.
- [ ] Pengesah jadwal (P5): "pejabat pengesah perlu ditetapkan"; rancangan tetap KaLab **[ASUMSI]** (OD-03).
- [x] Pemeriksaan kesiapan (P6, P8): checklist per sesi; KaLab/koordinator menetapkan tunda.
- [x] Bahan fisik (P9): sebagian kegiatan (sensor, mikrokontroler, filamen); N/A bila tanpa bahan.
- [x] Rubrik, penilai, remediasi (P14): dosen pengampu; nilai resmi di LMS/sistem akademik.
- [x] Survei kepuasan (P16, P17): Survei Layanan Laboratorium di situs FIK, akhir semester.
- [x] Kolom "Status" formulir asistensi (P11): laporan diperiksa dosen pengampu; dikembalikan untuk klarifikasi, bukan dihapus. Penggantian formulir dengan jurnal butuh persetujuan unit berwenang (OD-06).
- [ ] Laboran belum diwawancarai; jawaban yang bersifat arahan perlu divalidasi ke praktik nyata (OD-01).

**Untuk kelompok (Febriyan, Zahir)**
- [x] Dependensi addon: **`labfik_core`, `labfik_sdm`, `survey`** (kontrak Core I-7). Status Sesi 3 nilai (I-1) diterima Herrens, 16 Nov 2026.
- [x] Rencana Tindak Lanjut PKG-20: **tetap di modul Praktikum** (keputusan 14 Nov 2026, Kontrak Core f); calon entitas bersama untuk pengembangan berikutnya.
- [ ] PKG-17 dinyatakan "dicakup terbatas" (menutup pertanyaan terbuka di brief bersama setelah wawancara P9)? Jawaban P9 mendukung: bersyarat, N/A bila tanpa bahan.
- [ ] Admin/sekretariat lab memakai grup `labfik_laboran` atau grup baru (wawancara P19)?

## Langkah berikutnya

Langkah 0–10 sudah selesai (14–16 Nov 2026): [studi dokumen](../analisis/bedah-dokumen-praktikum.md), [kebutuhan](../rancangan/kebutuhan-praktikum.md), [proses bisnis](../rancangan/proses-bisnis-praktikum.md), [use case](../rancangan/use-case-praktikum.md), [expanded use case](../rancangan/expanded-use-case-praktikum.md), [SSD](../rancangan/ssd-praktikum.md), [conceptual model](../rancangan/conceptual-model-praktikum.md), [design class diagram](../rancangan/design-class-praktikum.md). Yang tersisa:

1. ~~Wawancara KaLab (P1–P19)~~: lembar terisi, rancangan sudah direkonsiliasi 20 Nov 2026. Sisa: pastikan lembar itu final dan disetujui KaLab (OD-01); wawancara laboran bila memungkinkan.
2. Konfirmasi judul, cakupan rancangan, dan dua aturan skor (PKG-19, PKG-20) ke Pak Widi.
3. Sampaikan usulan perubahan ke Febriyan (kontrak Core) dan Zahir (kontrak SDM) dari [audit-praktikum.md](../rancangan/audit-praktikum.md) bagian I.
4. Bab II 2.1 Observasi (as-is) dan 2.4 Rencana Pengujian dari eksepsi expanded use case dan AB-PRK.
