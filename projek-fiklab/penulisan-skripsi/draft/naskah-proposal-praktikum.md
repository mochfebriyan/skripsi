# Naskah Proposal Bab I dan Bab II (Modul Pelaksanaan Praktikum)

20 November 2026 · Herrens · PKG-15, 16, 17, 18, 19, 20
**Status: DRAF.** Masuk proposal. Gabungan [bab-1-praktikum-revisi.md](bab-1-praktikum-revisi.md) dan [bab-2-praktikum.md](bab-2-praktikum.md) setelah rekonsiliasi wawancara KaLab ([rekonsiliasi-wawancara-kalab-praktikum.md](../../analisis/rekonsiliasi-wawancara-kalab-praktikum.md)). *Sequence diagram* tidak dipakai (keputusan kelompok, 19 November 2026), sehingga subbab SSD dihapus dan nomor subbab, gambar, serta tabel sesudahnya digeser. Naskah ini disalin ke Google Doc tab proposal. Keputusan yang masih terbuka ada di [final-open-decisions.md](../../skripsi/final-open-decisions.md).

Judul usulan: Kustomisasi Modul Odoo untuk Pengelolaan Pelaksanaan Praktikum Berbasis Instrumen Monev Laboratorium (Studi Kasus: Laboratorium FIK UPN "Veteran" Jakarta) **[KONFIRMASI pembimbing]**

# BAB I PENDAHULUAN

## 1.1 Latar Belakang

Laboratorium merupakan sarana utama perguruan tinggi untuk menunjang pelaksanaan tridharma, terutama pembelajaran praktik yang membentuk kompetensi mahasiswa. Mutu layanan laboratorium dijamin melalui Sistem Penjaminan Mutu Internal (SPMI), yang wajib dikembangkan setiap perguruan tinggi dan dijalankan dalam siklus penetapan, pelaksanaan, evaluasi, pengendalian, dan peningkatan standar (Kementerian Pendidikan Tinggi, Sains, dan Teknologi, 2025). Dalam siklus tersebut, evaluasi hanya dapat dilakukan bila pelaksanaan meninggalkan rekaman yang dapat diperiksa.

Mulai tahun 2026, laboratorium di lingkungan Universitas Pembangunan Nasional "Veteran" Jakarta (UPNVJ) dinilai menggunakan Instrumen Monev Laboratorium UPNVJ 2026 v1.1 (Universitas Pembangunan Nasional "Veteran" Jakarta, 2026). Instrumen ini antara lain mengacu pada SNI ISO/IEC 17025:2017 tentang persyaratan umum kompetensi laboratorium (Badan Standardisasi Nasional, 2018). Instrumen menilai 21 indikator pada aspek pengelolaan, pengembangan, persiapan, proses, dan evaluasi dengan skor 1 sampai 4 per indikator. Indikator yang buktinya tidak dapat diverifikasi diberi skor 1, walaupun kegiatannya telah dilakukan. Dengan demikian, pemenuhan indikator ditentukan oleh tersedianya bukti yang dapat ditelusuri, bukan hanya oleh terlaksananya kegiatan.

Kegiatan praktikum dinilai melalui enam indikator, yang dalam penelitian ini diberi kode PKG-15 sampai PKG-20. PKG-15 (Persiapan 15) mensyaratkan jadwal penggunaan laboratorium dan modul praktikum tersedia sebelum setiap kegiatan. PKG-16 (Persiapan 16) mensyaratkan peralatan, perangkat lunak, dan utilitas dinyatakan siap sebelum setiap sesi, sedangkan PKG-17 (Persiapan 17) mensyaratkan bahan yang sesuai bagi praktikum yang memakai bahan fisik. PKG-18 (Proses 18) mensyaratkan sesi terlaksana sesuai jadwal, modul, dan waktu yang ditetapkan. PKG-19 (Evaluasi 19) mensyaratkan kompetensi praktikan dinilai secara individual dengan rubrik, dan PKG-20 (Evaluasi 20) mensyaratkan kepuasan pengguna diukur, dianalisis, dan dipakai untuk perbaikan layanan (Universitas Pembangunan Nasional "Veteran" Jakarta, 2026).

PKG-15 sampai PKG-19 dinilai dengan persentase unit yang memenuhi seluruh kriteria. Unitnya adalah sesi untuk PKG-15 sampai PKG-18 dan praktikan untuk PKG-19. Skor 4 diberikan bila 100% unit memenuhi, skor 3 untuk 90% sampai kurang dari 100%, skor 2 untuk 70% sampai kurang dari 90%, dan skor 1 di bawah 70%. PKG-20 dinilai dengan empat kriteria berurutan, mulai dari penetapan survei sampai pembandingan efektivitas perbaikan antarperiode (Universitas Pembangunan Nasional "Veteran" Jakarta, 2026). Artinya, setiap sesi dan setiap praktikan harus memiliki buktinya sendiri, dan bukti persiapan harus bertanggal sebelum sesi dimulai. Persyaratan ini sejalan dengan SNI ISO/IEC 17025:2017, yang mewajibkan verifikasi peralatan sebelum digunakan (klausul 6.4.4), rekaman teknis yang dibuat pada saat kegiatan dilakukan (klausul 7.5.1), serta umpan balik pelanggan yang dianalisis untuk perbaikan (klausul 8.6.2) (Badan Standardisasi Nasional, 2018).

Laboratorium Fakultas Ilmu Komputer (LabFIK) UPN "Veteran" Jakarta, yang menurut situs resmi FIK membawahkan delapan laboratorium bidang **[VALIDASI]**, akan menjalani monev tersebut. Studi dokumen terhadap prosedur dan data praktikum LabFIK menunjukkan bahwa kegiatan praktikum sudah berjalan, tetapi rekamannya belum dapat dihitung per sesi. Prosedur Operasional Baku (POB) Manajemen Praktikum dan Asistensi sudah disusun, tetapi belum disahkan. Pada *sheet* alokasi pertemuan asisten, kolom hari dan jam kosong pada seluruh 222 baris kelas selama tiga periode **[KONFIRMASI: izin KaLab mengutip angka agregat]**, dan tidak ada kolom ruang maupun jumlah mahasiswa, sehingga laboratorium tidak memegang daftar sesi praktikum yang bertanggal. Pemakaian laboratorium di luar praktikum dan penyelesaian bentrok jadwal juga belum diatur dalam POB. Akibatnya, jadwal yang disahkan, pemeriksaan bentrok ruang, dan kesesuaian kapasitas yang diminta PKG-15 belum dapat dibuktikan. Kondisi ini umum terjadi: penjadwalan laboratorium yang disusun tanpa rujukan jadwal bersama baru menemukan bentrok pada rapat persiapan (Warsono & Mulyono, 2022), dan praktikum yang dikelola secara manual kerap berjalan di luar rencana serta saling tumpang tindih (Iswanto & Mulyono, 2021).

Pelaksanaan sesi dilaporkan asisten melalui Google Form "Pelaksanaan Asistensi Praktikum", dengan 1.147 laporan selama empat periode. Pelaporan ini dibuat untuk keperluan honor asisten, sehingga hanya 64–75% sesi berasisten yang terlaporkan, dan kelas tanpa asisten, yang mencapai 42–56% kelas per periode, tidak memiliki rekaman sama sekali. Laporan yang ada juga memuat laporan ganda, durasi yang tidak valid, dan pengisian yang terlambat. Modul tidak berversi dan diunggah ulang pada setiap laporan, kesiapan sarana dicatat asisten sesudah sesi tanpa keputusan tunda, dan jejak pemakaian bahan hampir tidak ada. Penilaian praktikan tersimpan di LeADS dan presensi rinci di SIMPEL, tanpa rubrik dan tanpa tautan ke sesi. Kuesioner kepuasan sudah dilampirkan pada POB dan situs FIK menyediakan formulir Survei Layanan Laboratorium **[VALIDASI]**, tetapi data respons dan tindak lanjutnya tidak ditemukan di laboratorium **[KONFIRMASI KaLab]**. Pencatatan pemakaian laboratorium komputer yang manual memang cenderung lambat dan kurang akurat (Damanik et al., 2026), padahal survei kepuasan diperlukan agar laboratorium mengetahui atribut layanan yang belum memuaskan (Cahyaningrum et al., 2024). Akibatnya, skor aspek persiapan, proses, dan evaluasi berisiko rendah bukan karena kegiatannya tidak dilakukan, melainkan karena buktinya tidak tersedia per sesi dan per praktikan.

Wawancara dengan Kepala Laboratorium (KaLab) FIK pada November 2026 sejalan dengan gambaran tersebut. KaLab mengidentifikasi kendala berupa data jadwal yang berasal dari banyak pihak, gangguan teknis perangkat dan jaringan, pencatatan yang tersebar, serta bukti yang tidak berada dalam satu repositori, dan menyatakan bahwa daftar kendala aktual tersebut masih perlu divalidasi. KaLab juga memberi arahan bagi rancangan: laporan sesi diperiksa dosen pengampu dan dikembalikan untuk diperbaiki, bukan dihapus, bila ganda atau tidak sesuai; modul diberi versi, tanggal, dan pihak yang menyetujuinya; serta nilai resmi praktikan tetap berada di sistem akademik dan nilai individu tidak disalin ke sistem laboratorium **[KONFIRMASI: persetujuan akhir lembar wawancara oleh KaLab]**.

Sejumlah penelitian telah memanfaatkan sistem informasi untuk mengelola praktikum. Aji (2024) membangun sistem penjadwalan praktikum berbasis Android untuk menyampaikan jadwal dan mencegah bentrok antarmata kuliah, dosen, dan rombongan belajar. Warsono dan Mulyono (2022) merancang prototipe penjadwalan yang menyediakan rujukan jadwal lintas program studi secara *real-time*. Hidayati et al. (2025) mengembangkan M-Room berbasis Google Spreadsheet untuk pemesanan ruang laboratorium, pengecekan ketersediaan ruang, dan rekap pemakaian bulanan. Damanik et al. (2026) mengembangkan sistem informasi pemakaian laboratorium komputer yang mencakup jadwal, peminjaman, serta pelaporan kerusakan dan pemeliharaan perangkat. Aditia et al. (2023) menerapkan sistem kehadiran praktikum berbasis *QR code* untuk menggantikan kartu kontrol kertas. Wijaya et al. (2022) menurunkan kebutuhan sistem informasi manajemen laboratorium dari klausul-klausul SNI ISO/IEC 17025:2017.

Penelitian-penelitian tersebut menangani penjadwalan, kondisi perangkat, atau kehadiran secara terpisah, dan tidak dirancang untuk menghasilkan bukti penilaian mutu. Belum ditemukan penelitian yang menautkan persiapan, pelaksanaan, dan evaluasi praktikum pada unit sesi yang sama, lalu menghitung pemenuhan setiap indikator monev beserta buktinya.

Permasalahan bukti tersebut tidak hanya terjadi pada praktikum, sehingga ditangani melalui proyek bersama LabFIK Compliance, yaitu sistem berbasis Odoo 17 Community yang mencakup 21 indikator instrumen dalam modul tata kelola dan dokumen, sumber daya manusia dan kompetensi, pelaksanaan praktikum, aset, serta keselamatan. Seluruh modul memakai data bersama, seperti personel, periode, ruang, dan sesi praktikum, sehingga satu fakta cukup dicatat sekali dan dapat menjadi bukti bagi lebih dari satu indikator; sistem yang dibangun terpisah per unit cenderung menghasilkan data ganda dan tidak sinkron (Ulya et al., 2024). Odoo dipilih karena *open source* serta dapat dikonfigurasi dan dikustomisasi sesuai kebutuhan organisasi (Nurrohmah & Wiratama, 2023), dan penerapannya di LabFIK telah dicontohkan oleh Anandar (2026) pada perencanaan asisten praktikum dengan OpenEduCat. Penelitian ini tidak memakai OpenEduCat; sesi praktikum dirancang sebagai data bersama milik proyek agar modul lain cukup bergantung pada addon bawaan Odoo.

Penelitian ini menangani modul Pelaksanaan Praktikum, yang memegang PKG-15 sampai PKG-20 dan membangkitkan sesi bertanggal yang juga dipakai modul lain. Modul merekam persiapan (jadwal yang disahkan, pemakaian laboratorium, versi modul, dan kesiapan sarana per sesi), proses (jurnal sesi yang diverifikasi dosen kelas dan perubahan sesi yang disetujui), serta evaluasi (tautan bukti penilaian LeADS per kelas tanpa nilai individu, dan survei kepuasan beserta tindak lanjutnya). Status setiap indikator dihitung dari rekaman tersebut; untuk PKG-20, sistem hanya menunjukkan kriteria tertinggi yang datanya lengkap, sedangkan skor akhir tetap ditetapkan penilai. Sistem ini adalah alat pencatatan, pembuktian, dan pemantauan, dan tidak menjamin kenaikan skor monev, karena skor tetap bergantung pada terlaksananya kegiatan.

## 1.2 Identifikasi Masalah

Berdasarkan latar belakang tersebut, masalah pada persiapan, proses, dan evaluasi praktikum di LabFIK diidentifikasi sebagai berikut:

1. Laboratorium tidak memegang jadwal sesi praktikum bertanggal yang disahkan, bentrok ruang dan kesesuaian kapasitas tidak diperiksa, dan pemakaian laboratorium di luar praktikum tidak tercatat. Akibatnya, kriteria jadwal pada PKG-15 tidak dapat dibuktikan.
2. Modul praktikum tidak berversi dan tidak terbukti tersedia sebelum sesi. Akibatnya, kriteria modul berlaku pada PKG-15 tidak dapat dibuktikan.
3. Kesiapan alat, perangkat lunak, dan utilitas dicatat asisten sesudah sesi dan tanpa keputusan tunda. Akibatnya, PKG-16 tidak dapat dihitung per sesi.
4. Bahan untuk praktikum yang memakai bahan fisik tidak diperiksa sebelum sesi, dan penggantian bahan tidak tercatat. Akibatnya, PKG-17 tidak dapat dibuktikan untuk sesi yang mensyaratkannya.
5. Pelaksanaan sesi hanya dilaporkan untuk keperluan honor asisten, kelas tanpa asisten tidak terekam, laporan tidak diperiksa sehingga laporan ganda dan durasi yang tidak valid ikut terhitung, dan perubahan sesi tidak tercatat persetujuannya. Akibatnya, PKG-18 tidak dapat dihitung terhadap seluruh sesi yang direncanakan.
6. Bukti penilaian individual berada di LeADS tanpa tautan ke kelas di laboratorium, dan rubrik penilaian belum ada. Akibatnya, PKG-19 tidak dapat ditelusuri.
7. Data respons survei kepuasan pengguna tidak ditemukan di laboratorium, kuesionernya belum mencakup seluruh aspek yang diminta instrumen, dan belum ditindaklanjuti dalam satu rangkaian. Akibatnya, kriteria berurutan PKG-20 tidak dapat dibuktikan.
8. Pemenuhan keenam indikator dihitung manual menjelang monev dan tidak tertelusur ke sesi, kelas, atau survei asalnya. Akibatnya, pemenuhan indikator tidak dapat dipantau sepanjang periode penilaian.

## 1.3 Batasan Masalah

Agar penelitian lebih terarah, ruang lingkupnya dibatasi sebagai berikut:

1. Penelitian mencakup enam indikator Instrumen Monev Laboratorium UPNVJ 2026 v1.1, yaitu PKG-15 (jadwal dan modul), PKG-16 (kesiapan alat dan perangkat lunak), PKG-17 (bahan praktikum), PKG-18 (sesi terlaksana), PKG-19 (penilaian individual), dan PKG-20 (kepuasan pengguna). PKG-17 hanya diterapkan pada sesi yang modulnya mencantumkan bahan.
2. Studi kasus dilakukan pada praktikum di Laboratorium FIK UPN "Veteran" Jakarta.
3. Modul dikembangkan sebagai kustomisasi Odoo 17 Community tanpa OpenEduCat dan tanpa addon Enterprise, sebagai bagian dari proyek LabFIK Compliance.
4. Data bersama, yaitu personel, jabatan, periode, ruang, mata kuliah, kelas, sesi, alat, dan bahan, ditempatkan di addon inti proyek. Penelitian ini mengisi mata kuliah, kelas, dan sesi, tetapi tidak mengembangkan master lain. Pengesahan dokumen memakai alur modul Tata Kelola, dan penugasan petugas dibaca dari modul SDM.
5. Data alat hanya dibaca sebagai peringatan pada pemeriksaan kesiapan. Penelitian ini tidak mengelola kalibrasi, stok, inventaris, maupun pemeliharaan alat dan bahan.
6. Jadwal kelas dari fakultas masuk melalui impor berkas. Penilaian praktikan tetap dilakukan di LeADS dan presensi rinci tetap dicatat di SIMPEL; modul hanya menyimpan tautan bukti penilaian, rubrik, dan rekap kelengkapan penilaian per kelas, serta tautan presensi pada jurnal sesi. Nilai individu, NIM, dan nama praktikan tidak disalin ke modul, tanpa integrasi langsung dengan SIAKAD, LeADS, maupun SIMPEL.
7. Rancangan dibatasi pada fitur yang dibutuhkan untuk membuktikan kriteria instrumen. Penjadwalan otomatis, kalender libur, pengingat, pemeriksaan per unit komputer, rekap honor asisten, register insiden, survei pelaksanaan asisten, dan penyelarasan survei dengan EDOM tidak dirancang.
8. Sistem menghitung persentase PKG-15 sampai PKG-18 dan persentase kelas berbukti PKG-19 dari rekaman yang tersimpan. Persentase praktikan yang dinilai lengkap pada PKG-19 hanya bersifat indikatif karena berasal dari rekap per kelas, sedangkan pemeriksaan per praktikan dilakukan penilai di LeADS. Untuk PKG-20, sistem hanya menunjukkan kriteria tertinggi yang datanya lengkap. Sistem tidak menjamin kenaikan skor monev dan tidak menggantikan penilaian oleh penilai.
9. Data uji dan data demo bersifat fiktif; data nyata hanya dikutip sebagai angka agregat.

## 1.4 Tujuan dan Manfaat

### 1.4.1 Tujuan

Tujuan penelitian ini adalah sebagai berikut:

1. Menganalisis proses persiapan, pelaksanaan, dan evaluasi praktikum di LabFIK yang berjalan saat ini terhadap kriteria PKG-15 sampai PKG-20 pada Instrumen Monev Laboratorium UPNVJ 2026 v1.1.
2. Merancang modul Odoo untuk pelaksanaan praktikum dengan pendekatan berorientasi objek, yang menautkan setiap rekaman persiapan, pelaksanaan, dan penilaian ke sesi atau kelas asalnya.
3. Mengimplementasikan dan menguji modul tersebut sehingga pemenuhan keenam indikator dapat dihitung atau ditunjukkan dan dapat ditelusuri ke buktinya.

### 1.4.2 Manfaat

Manfaat penelitian ini adalah sebagai berikut:

1. Bagi LabFIK: jadwal, kesiapan, pelaksanaan, penilaian, dan kepuasan pengguna tercatat pada sesi dan periode yang sama, sehingga bentrok dan ketidaksiapan dapat diketahui sebelum sesi dan bukti monev tidak perlu dikumpulkan manual.
2. Bagi laboran, asisten, dan dosen: pemeriksaan kesiapan, penerbitan modul, jurnal sesi beserta verifikasinya, dan tautan penilaian dilakukan melalui alur yang sama untuk setiap sesi, tanpa bergantung pada pelaporan untuk honor.
3. Bagi proyek LabFIK Compliance: sesi bertanggal yang dihasilkan modul ini menjadi dasar bagi indikator lain, seperti penugasan petugas pada modul SDM.
4. Bagi penelitian selanjutnya: rancangan modul dapat dikembangkan untuk fitur yang dibatasi pada penelitian ini, seperti integrasi langsung dengan sistem universitas.

## 1.5 Jadwal Kegiatan

Jadwal kegiatan penelitian ditunjukkan pada Tabel 1.1. Tanggal untuk kegiatan yang sudah selesai diambil dari riwayat dokumen rancangan; tanggal kegiatan berikutnya belum ditetapkan.

Tabel 1.1 Jadwal Kegiatan

| No | Kegiatan | Waktu | Status |
|---|---|---|---|
| 1 | Analisis indikator PKG-15 sampai PKG-20 dan studi dokumen | 14–16 November 2026 | Selesai (draf) |
| 2 | Kebutuhan sistem dan proses bisnis TO-BE | 14–18 November 2026 | Selesai (draf) |
| 3 | *Use case*, *expanded use case*, *conceptual model*, dan *design class diagram* | 16–18 November 2026 | Selesai (draf) |
| 4 | Wawancara KaLab | November 2026 | Selesai; persetujuan akhir lembar wawancara menunggu KaLab |
| 5 | Penyesuaian rancangan dengan hasil wawancara | 20 November 2026 | Selesai (draf) |
| 6 | Penyusunan proposal (Bab I dan Bab II) | November 2026 | Berjalan |
| 7 | Wawancara laboran | [diisi] | Belum |
| 8 | Bimbingan dan revisi rancangan | [diisi] | Belum |
| 9 | Implementasi modul | [diisi] | Belum |
| 10 | Pengujian *black box*, kecocokan status monev, dan UAT | [diisi] | Belum |
| 11 | Penyusunan laporan akhir | [diisi] | Belum |

# BAB II RANCANGAN PROYEK

## 2.1 Observasi

Observasi bertujuan memahami cara LabFIK mengelola pelaksanaan praktikum saat ini dan membandingkannya dengan kriteria Instrumen Monev Laboratorium UPNVJ 2026, sebagai dasar usulan solusi pada subbab 2.2.

### 2.1.1 Metode Observasi

Observasi dilakukan dengan tiga cara: studi dokumen dan data yang dipakai LabFIK untuk mengelola praktikum; telaah Instrumen Monev untuk PKG-15 sampai PKG-20 beserta klausul SNI ISO/IEC 17025:2017 yang dirujuknya; serta wawancara dengan KaLab pada November 2026 memakai lembar berisi pertanyaan umum dan 19 pertanyaan pelaksanaan praktikum (P1–P19). Jawaban wawancara dibedakan menjadi fakta yang bersumber dari situs resmi FIK, yang dipakai sebagai kondisi saat ini; usulan tata kelola, yang dipakai sebagai arahan rancangan dan tidak dianggap praktik yang sudah berjalan; serta hal yang masih perlu dikonfirmasi **[KONFIRMASI: persetujuan akhir lembar wawancara oleh KaLab]**. Wawancara dengan laboran belum dilaksanakan.

Dokumen yang dikaji ditunjukkan pada Tabel 2.1. Draf hanya dipakai sebagai pembanding format, bukan bukti kondisi laboratorium.

Tabel 2.1 Dokumen yang Dikaji

| No | Dokumen | Sifat | Periode | Indikator |
|---|---|---|---|---|
| D1 | Prosedur Operasional Baku (POB) Manajemen Praktikum dan Asistensi FIK, 17 langkah dan 10 lampiran | Nyata, belum disahkan | 2025 | PKG-15–20 |
| D2 | *Sheet* Alokasi Pertemuan Asisten Praktikum | Data nyata | 2025/2026 Ganjil s.d. 2026/2027 Ganjil (3 periode) | PKG-15, 18 |
| D3 | Google Form Pelaksanaan Asistensi Praktikum beserta *sheet* responsnya (1.147 laporan) | Data nyata | 2024/2025 Genap s.d. 2026/2027 Ganjil (4 periode) | PKG-15, 16, 18 |
| D4 | Paket dokumen manajemen praktikum 2026 (23 dokumen) | Draf **[VALIDASI ke KaLab]** | 2026 | PKG-15–20 |
| D5 | Paket dokumen monev laboratorium | Draf | 2026 | PKG-15–20 |
| D6 | Lembar wawancara KaLab beserta panduan validasinya | Data primer; jawaban berupa fakta situs FIK, usulan tata kelola, atau hal yang perlu dikonfirmasi | November 2026 | PKG-15–20 |

D2 dan D3 memuat data pribadi asisten dan dosen, sehingga yang diambil hanya struktur kolom dan angka agregat. Dokumen nyata tidak ditemukan untuk jadwal kuliah praktikum bertanggal, daftar perangkat lunak dan lisensinya, stok bahan, rubrik penilaian, rekap nilai, dan hasil survei kepuasan.

### 2.1.2 Kondisi Saat Ini

Angka pada subbab ini adalah olahan penulis atas D2 dan D3 dan hanya dikutip sebagai angka agregat **[KONFIRMASI: izin KaLab mengutip angka agregat]**.

**Prosedur.** POB Manajemen Praktikum dan Asistensi (D1) sudah disusun dalam lima kelompok tahap, yaitu perencanaan, pelaksanaan, evaluasi, pengendalian, dan peningkatan, tetapi belum disahkan: nomor dokumen, tanggal efektif, dan lembar pengesahan masih kosong.

**Jadwal dan ruang.** POB menyebut asisten berkoordinasi dengan dosen berdasarkan tabel jadwal kelas, tetapi tabel tersebut tidak dilampirkan dan berada di luar laboratorium. Pada D2, kolom hari, jam mulai, dan jam selesai kosong di seluruh 222 baris kelas selama tiga periode, dan tidak ada kolom ruang maupun jumlah mahasiswa. Laboratorium tidak memegang daftar sesi bertanggal, sehingga jumlah sesi yang seharusnya terlaksana tidak dapat dihitung dan bentrok ruang tidak dapat diperiksa sebelum semester. POB juga tidak mengatur pemakaian laboratorium di luar praktikum maupun penyelesaian bentrok. Menurut KaLab, yang merujuk situs resmi FIK, pemakaian ruang di luar praktikum diajukan melalui formulir daring peminjaman ruang yang memuat pemohon, tujuan, waktu, jumlah peserta, ruang, dan kebutuhan fasilitas **[VALIDASI]**, tetapi rekaman keputusan dan pemeriksaan bentroknya tidak ditemukan.

**Modul.** Template modul pada lampiran POB memiliki kolom penyusun, pereviu, dan pengesah, tetapi tanpa nomor versi. Dalam praktik, asisten mengunggah ulang modul pada setiap laporan: dari 1.064 laporan yang memuat modul, terdapat 1.062 berkas berbeda, sehingga tidak ada modul acuan yang dapat dibuktikan tersedia sebelum sesi.

**Kesiapan sarana dan bahan.** POB merancang pemantauan kesiapan oleh laboran per kelas dan per ruang, tetapi dalam praktik kesiapan dicatat asisten melalui D3 sesudah sesi. Sebanyak 104 laporan menyatakan "Siap" sekaligus mencatat kendala, dan 11 sesi "Belum Siap" tetap dilaksanakan tanpa keputusan tunda. Kendala sarana muncul pada sekitar 14% laporan, terutama komputer (31 laporan), jaringan (27), perangkat lunak (22), proyektor dan audio (16), serta jumlah komputer yang kurang (8). Jejak bahan habis pakai hanya ada pada tiga laporan (praktik *crimping* kabel jaringan), sejalan dengan keterangan KaLab bahwa hanya sebagian kegiatan yang memakai bahan fisik, seperti sensor, mikrokontroler, dan filamen.

**Pelaksanaan sesi.** D3 hanya diisi asisten dan direkap per asisten untuk keperluan honor, bukan sebagai bukti mutu. Akibatnya, kelas tanpa asisten, yaitu 56%, 42%, dan 56% dari seluruh kelas pada tiga periode, tidak memiliki rekaman, dan pada kelas berasisten pun laporan hanya mencakup 75% dan 64% sesi. Terdapat 62 laporan ganda, 148 laporan (13%) dengan durasi tidak valid, median keterlambatan pelaporan hingga 29,5 hari pada periode terburuk, 55 sesi daring tanpa persetujuan tercatat, dan 70 laporan dengan asisten yang berbeda dari rencana. Presensi laboran tidak dicatat, presensi praktikan hanya berupa jumlah, penyesuaian jadwal diserahkan kepada asisten tanpa formulir yang dilampirkan, dan tidak ada pemeriksaan laporan sebelum direkap.

**Penilaian.** Penilaian praktikan dikerjakan dosen di LeADS UPNVJ. Formulir laporan dan lembar asistensi tidak memiliki kolom nilai, rubrik, atau umpan balik, dan template modul hanya mencantumkan bobot nilai, sehingga laboratorium tidak memegang bukti penilaian individual.

**Kepuasan pengguna.** Kuesioner peserta pada lampiran POB berisi 15 butir skala 1–5 dan satu butir saran, meminta nama praktikan, tidak memuat butir keselamatan dan akses, serta tidak menetapkan populasi dan target responden. Menurut KaLab, situs FIK juga menyediakan formulir Survei Layanan Laboratorium dan survei pelaksanaan asisten **[VALIDASI]**, tetapi data respons dan tindak lanjutnya tidak ditemukan **[KONFIRMASI: lokasi data respons]**. POB sudah memiliki lembar evaluasi kendala dengan pola penyebab, solusi, penanggung jawab, dan tenggat yang dapat dijadikan dasar rencana tindak lanjut.

**Aliran informasi.** Dari struktur D1–D3, informasi praktikum mengalir melalui media terpisah: jadwal kelas dari fakultas, alokasi asisten di D2, laporan sesi di D3 yang direkap untuk honor, modul sebagai lampiran laporan, nilai di LeADS, dan presensi rinci di SIMPEL. Tidak ada data yang menghubungkan rencana sesi, kesiapan, pelaksanaan, dan penilaian, sehingga satu indikator monev harus dijawab dengan mencocokkan beberapa media secara manual. KaLab mengidentifikasi kendala yang sejalan, yaitu data jadwal dari banyak pihak, pencatatan yang tersebar, dan bukti yang tidak berada dalam satu repositori, dengan catatan bahwa daftar kendala aktual masih perlu divalidasi.

**Arahan KaLab untuk rancangan.** KaLab juga memberi arahan tata kelola yang dipakai pada subbab 2.3 dan, karena berupa usulan, tidak dimasukkan ke kondisi saat ini: (1) laboratorium memetakan kelas ke ruang berdasarkan kapasitas dan spesifikasi, dan pejabat pengesah jadwal perlu ditetapkan; (2) modul disusun dosen pengampu atau koordinator mata kuliah, diberi versi, tanggal, dan pihak yang menyetujui, dan perubahan mendadak wajib disertai catatan revisi; (3) kesiapan diperiksa dengan daftar periksa singkat sebelum setiap sesi; (4) catatan sesi diisi asisten atau dosen yang hadir, diperiksa dosen pengampu, dan laporan ganda atau tidak sesuai dikembalikan untuk diperbaiki, bukan dihapus; (5) nilai resmi tetap di sistem akademik, dan laboratorium cukup menyimpan rubrik, tautan, serta rekap kelengkapan penilaian per kelas; (6) survei dilaksanakan di akhir semester untuk mahasiswa, dosen, asisten, dan pengguna ruang, lalu ditindaklanjuti dengan penanggung jawab dan tenggat; serta (7) hak akses berbasis peran, dengan admin atau sekretariat laboratorium mengelola formulir dan jadwal.

### 2.1.3 Kesenjangan terhadap Instrumen

Perbandingan kriteria setiap indikator dengan kondisi saat ini, beserta sumber datanya, ditunjukkan pada Tabel 2.2.

Tabel 2.2 Kesenjangan Kondisi Saat Ini terhadap Instrumen Monev

| Indikator | Kriteria instrumen (ringkas) | Kondisi saat ini (sumber) | Kesenjangan |
|---|---|---|---|
| PKG-15 Jadwal dan modul tersedia sebelum kegiatan | C1 jadwal sah dan dipublikasikan sebelum sesi; C2 tanpa bentrok ruang; C3 sesuai kapasitas ruang; C4 modul berlaku tersedia sebelum sesi | Hari dan jam kosong di 222 baris kelas, tanpa ruang dan jumlah mahasiswa; bentrok dan pemakaian lab lain tidak diatur POB; keputusan peminjaman ruang tidak terekam; modul tanpa versi (1.062 berkas berbeda dari 1.064 laporan) (D1, D2, D3, D6) | Belum ada jadwal sesi yang disahkan, pemeriksaan bentrok dan kapasitas, serta modul berversi |
| PKG-16 Alat dan perangkat lunak siap sebelum sesi | S1 diperiksa sebelum sesi; S2 semua butir wajib siap; S3 perangkat lunak sesuai modul dan berlisensi; S4 keputusan siap atau tunda tercatat | Dicatat asisten sesudah sesi; 104 laporan "Siap" dengan kendala; 11 sesi "Belum Siap" tetap berjalan (D3) | Belum ada pemeriksaan oleh laboran sebelum sesi dengan keputusan yang tercatat |
| PKG-17 Bahan sesuai sebelum sesi (bersyarat) | B1 bahan diperiksa sebelum sesi; B2 jumlah, mutu, dan label sesuai; B3 penggantian bahan disetujui | Jejak bahan hanya pada 3 laporan (D3) | Belum ada daftar bahan per modul dan pemeriksaannya |
| PKG-18 Sesi terlaksana sesuai jadwal | C1 terlaksana; C2 sesuai jadwal atau perubahan disetujui; C3 durasi memenuhi; C4 sesuai modul; C5 presensi dan *log book* lengkap | Pencatatan untuk honor dan tidak diperiksa; 42–56% kelas tanpa rekaman; cakupan laporan 64–75%; laporan ganda, durasi tidak valid, terlambat; perubahan sesi tanpa persetujuan (D2, D3) | Belum ada satu jurnal per sesi untuk semua kelas yang diperiksa penanggung jawab kelas, dan belum ada perubahan sesi yang disetujui |
| PKG-19 Penilaian individual | P1 bukti unjuk kerja individual; P2 rubrik; P3 umpan balik; P4 remediasi | Penilaian di LeADS; laboratorium tidak memegang bukti; rubrik belum ada (D1, D3) | Belum ada tautan bukti penilaian per kelas dan rubrik pada modul |
| PKG-20 Kepuasan pengguna | K1 survei ditetapkan; K2 mencakup enam aspek dan target respons; K3 dilaksanakan dan dianalisis; K4 ditindaklanjuti dan dibandingkan antarperiode | Kuesioner POB dan formulir survei situs FIK ada, tetapi data respons dan tindak lanjut tidak ditemukan; kuesioner POB belum mencakup keselamatan dan akses (D1, D6) | Belum ada survei per periode yang ditetapkan, dianalisis, dan ditindaklanjuti |

Kesenjangan ini menunjukkan bahwa masalah utamanya bukan ketiadaan kegiatan, melainkan ketiadaan rekaman yang dibuat pada saat kegiatan oleh orang yang bertanggung jawab, sehingga kegiatan tidak dapat dibuktikan saat monev.

### 2.1.4 Pelaku dan Perannya Saat Ini

Pelaku pengelolaan praktikum menurut POB dan data yang dikaji, beserta posisinya terhadap sistem usulan, ditunjukkan pada Tabel 2.3.

Tabel 2.3 Pelaku Pengelolaan Praktikum

| No | Pelaku | Peran saat ini | Posisi terhadap sistem usulan |
|---|---|---|---|
| 1 | Kepala Laboratorium | Mengelola praktikum, meninjau alokasi, mengevaluasi kendala dan kuesioner | Pengguna sistem |
| 2 | Laboran dan teknisi (termasuk admin atau sekretariat laboratorium bila ada) | Menyiapkan sarana, memantau alokasi dan kesiapan secara manual | Pengguna sistem dengan hak akses laboran **[KONFIRMASI: peran admin]** |
| 3 | Asisten praktikum | Membantu sesi, melaporkan sesi melalui Google Form untuk honor | Pengguna sistem |
| 4 | Dosen | Memberi materi, memperbarui modul, menilai di LeADS | Pengguna sistem; menerbitkan modul (koordinator mata kuliah) dan memverifikasi jurnal sesi kelasnya |
| 5 | Praktikan dan pengguna ruang | Mengikuti praktikum atau memakai ruang, mengisi kuesioner dan formulir peminjaman | Mengisi survei tanpa akun; permintaan peminjaman dicatat laboran |
| 6 | Tim jadwal fakultas | Menyusun jadwal kelas praktikum | Di luar sistem; berkasnya diimpor laboran setelah kelas dipetakan ke ruang oleh laboratorium |
| 7 | Koordinator Program Studi, Wakil Dekan, Dekan, Tata Usaha | Mengajukan dan menyetujui alokasi, mengesahkan POB, mengurus honor | Di luar sistem |
| 8 | LeADS, SIMPEL, Google Form | Penilaian, presensi rinci, laporan sesi | LeADS dan SIMPEL ditautkan; Google Form digantikan |

## 2.2 Usulan Solusi

### 2.2.1 Gambaran Solusi

Solusi yang diusulkan adalah modul Pelaksanaan Praktikum di atas Odoo 17 Community sebagai bagian dari sistem LabFIK Compliance, yang memegang PKG-15 sampai PKG-20 dan membangkitkan Sesi praktikum yang juga dipakai modul lain. Benang merahnya, setiap sesi dapat ditelusuri dari rencana, kesiapan, pelaksanaan, sampai penilaian, dan direkam saat kegiatan terjadi oleh orang yang bertugas. Sesi bertanggal menjadi tulang punggung: jadwal membangkitkan sesi, laboran memeriksa kesiapannya, petugas mengirim jurnalnya, dan dosen kelas memverifikasinya. Versi modul menjadi daftar kebutuhan, karena perangkat lunak, bahan, dan rubrik yang tercantum di dalamnya menjadi acuan pemeriksaan kesiapan dan penilaian. Status indikator tidak diisi manual, tetapi dihitung dari rekaman tersebut. Susunan addon dan pembagian tanggung jawab antarmodul dijelaskan pada subbab 2.3.1.

### 2.2.2 Fitur Utama

Rancangan dibatasi dengan prinsip titik tengah (*sweet spot*): setiap kriteria instrumen harus dapat dibuktikan, tetapi fitur yang tidak dibutuhkan untuk itu dan menambah kerumitan tidak dirancang. Lapis Inti adalah fitur yang bila tidak ada membuat suatu kriteria tidak terbukti, sedangkan lapis Pelengkap memperkuat rancangan dengan biaya kecil. Fitur per area ditunjukkan pada Tabel 2.4, sedangkan fitur yang tidak dirancang sesuai dengan batasan masalah pada subbab 1.3.

Tabel 2.4 Fitur Utama per Area

| Area | Inti | Pelengkap |
|---|---|---|
| Jadwal dan modul (PKG-15) | Impor jadwal kelas dan pembangkitan sesi bertanggal; pemeriksaan bentrok ruang dan kapasitas; penetapan jadwal yang disahkan dan ditandatangani; pengajuan pemakaian laboratorium dengan persetujuan; versi modul berisi berkas, perangkat lunak, bahan, dan rubrik yang disetujui dosen koordinator mata kuliah; jadwal terpadu dan rekaman konflik | Impor mata kuliah dan kelas dari *sheet* alokasi; penarikan pengajuan; notifikasi pengajuan dan keputusan |
| Kesiapan (PKG-16, 17) | Pemeriksaan kesiapan per sesi dengan butir per kategori dan keputusan siap atau tunda; butir bahan dengan persetujuan penggantian | Rekap kesiapan per ruang; peringatan alat yang tidak tersedia dari master alat bersama |
| Pelaksanaan (PKG-18) | Jurnal sesi berisi jam aktual, modul yang dipakai, presensi petugas, jumlah praktikan hadir, dan *log book*; verifikasi jurnal oleh dosen kelas dengan pengembalian beralasan; perubahan sesi dengan persetujuan dan sesi pengganti | Rekap keterlaksanaan per kelas; penanda jurnal terlambat; penanda petugas yang tidak sesuai penugasan |
| Penilaian (PKG-19) | Tautan bukti penilaian LeADS per kelas; rubrik pada versi modul | Rekap kelengkapan penilaian per kelas berupa berkas rekap dan jumlah praktikan yang dinilai lengkap, tanpa data per praktikan |
| Kepuasan (PKG-20) | Survei per periode dengan enam aspek, populasi, dan target respons; respons anonim; evaluasi dan rencana tindak lanjut; penilaian efektivitas | Pembatalan penetapan survei sebelum dibuka |
| Status monev | Persentase PKG-15–18, persentase kelas berbukti PKG-19 (ditambah persentase indikatif praktikan lengkap bila ada rekap), kriteria tertinggi PKG-20, laporan bukti untuk penilai | — |

Hubungan masalah M1–M8 (butir 1–8 subbab 1.2) dengan kebutuhan, usulan solusi, dan kriteria yang dibuktikan ditunjukkan pada Tabel 2.5.

Tabel 2.5 Matriks Masalah, Kebutuhan, dan Usulan Solusi

| Masalah | Kebutuhan | Usulan solusi (fitur) | Kriteria |
|---|---|---|---|
| M1. Jadwal sesi bertanggal yang disahkan tidak ada; bentrok dan kapasitas tidak diperiksa; pemakaian lab lain tidak tercatat | KF-PRK-01–11, 45, 47, 49 | Sesi dibangkitkan dari jadwal kelas, diperiksa bentrok dan kapasitasnya, lalu disahkan; pemakaian lab diajukan dan diputuskan (impor jadwal, penetapan jadwal, pemakaian laboratorium, laporan jadwal) | PKG-15 C1–C3 |
| M2. Modul tidak berversi dan tidak terbukti tersedia sebelum sesi | KF-PRK-12–14 | Satu versi modul berlaku per mata kuliah per periode, disetujui dosen koordinator, berisi berkas, rubrik, perangkat lunak, dan bahan (versi modul) | PKG-15 C4 |
| M3. Kesiapan dicatat asisten sesudah sesi, tanpa keputusan tunda | KF-PRK-15–18, 21, 52 | Pemeriksaan oleh laboran sebelum sesi dengan butir dari modul dan keputusan siap atau tunda (pemeriksaan kesiapan) | PKG-16 S1–S4 |
| M4. Bahan tidak diperiksa dan penggantiannya tidak tercatat | KF-PRK-19, 20 | Butir bahan dari daftar bahan modul; penggantian disetujui dosen kelas (butir bahan, persetujuan substitusi) | PKG-17 B1–B3 (bersyarat) |
| M5. Pelaksanaan dicatat untuk honor; kelas tanpa asisten tidak terekam; laporan tidak diperiksa; perubahan sesi tanpa persetujuan | KF-PRK-22–30, 46, 47, 49, 51, 53, 54 | Satu jurnal per sesi untuk semua kelas, diverifikasi dosen kelas; perubahan sesi diputuskan KaLab (jurnal sesi, verifikasi jurnal, perubahan sesi, laporan pelaksanaan) | PKG-18 C1–C5 |
| M6. Bukti penilaian individual dan rubrik tidak ada di laboratorium | KF-PRK-31, 32, 55 | Tautan bukti penilaian LeADS per kelas, rubrik pada versi modul, dan rekap kelengkapan sebagai pelengkap (penilaian kelas) | PKG-19 P1–P4 |
| M7. Survei tanpa data respons, belum mencakup seluruh aspek, dan tidak ditindaklanjuti | KF-PRK-33–38, 48 | Survei per periode yang ditetapkan, diisi anonim, dievaluasi, dan dinilai efektivitas tindak lanjutnya (survei, evaluasi survei, laporan survei) | PKG-20 K1–K4 |
| M8. Status indikator dihitung manual dan tidak tertelusur | KF-PRK-39–44 | Status dihitung dari rekaman dan setiap angka tertaut ke sumbernya (status monev, laporan bukti) | PKG-15–20 |

### 2.2.3 Kebutuhan Sistem

Kebutuhan fungsional dibedakan menjadi kebutuhan tampak (*evident*), yang dikerjakan pengguna melalui sistem, dan tersembunyi (*hidden*), yang dikerjakan sistem tanpa diminta (Wazlawick, 2024, hlm. 51). Modul ini memiliki 54 kebutuhan fungsional, yaitu 43 lapis Inti dan 11 lapis Pelengkap. KF-PRK-53 sampai 55 ditambahkan dari hasil wawancara KaLab, dan kebutuhan impor nilai (KF-PRK-50) dihapus tanpa memakai ulang nomornya. Ringkasannya ditunjukkan pada Tabel 2.6; rinciannya dimuat di lampiran.

Tabel 2.6 Ringkasan Kebutuhan Fungsional

| Kelompok | Kode | Isi ringkas | Inti | Pelengkap |
|---|---|---|---|---|
| A. Jadwal dan sesi | KF-PRK-01–11 | Mengelola mata kuliah dan kelas, impor jadwal dan pembangkitan sesi, penolakan bentrok, peringatan kapasitas, penetapan jadwal, pemakaian laboratorium, jadwal terpadu, rekaman konflik | 10 | 1 |
| B. Versi modul | KF-PRK-12–14 | Menerbitkan versi modul, menjaga satu versi berlaku, membaca modul berlaku | 3 | 0 |
| C. Kesiapan | KF-PRK-15–21 | Pemeriksaan kesiapan, butir otomatis dari modul, lisensi, keputusan, butir bahan, persetujuan penggantian, rekap kesiapan | 6 | 1 |
| D. Pelaksanaan sesi | KF-PRK-22–30 | Jurnal sesi, presensi petugas, *log book*, pengiriman jurnal, status sesi, perubahan sesi, rekap keterlaksanaan, penanda terlambat | 7 | 2 |
| E. Penilaian | KF-PRK-31–32 | Penilaian kelas dengan tautan LeADS, daftar belum lengkap | 1 | 1 |
| F. Kepuasan | KF-PRK-33–38 | Menyusun dan menetapkan survei, mengisi survei, evaluasi dan tindak lanjut, efektivitas, rekap per aspek | 6 | 0 |
| G. Status monev | KF-PRK-39–44 | Persentase dan kriteria tertinggi, laporan bukti, pengaturan modul, jejak audit | 6 | 0 |
| H. Temuan tabel status × transisi | KF-PRK-45–52 | Pencabutan jadwal, penolakan perubahan, penarikan pengajuan, pembatalan penetapan survei, notifikasi, penanda penugasan, pembacaan master alat (KF-PRK-50 dihapus) | 2 | 5 |
| I. Hasil wawancara KaLab | KF-PRK-53–55 | Verifikasi jurnal oleh dosen kelas, pengembalian jurnal beralasan, rekap kelengkapan penilaian per kelas | 2 | 1 |
| **Jumlah** | | | **43** | **11** |

Kebutuhan nonfungsional dikelompokkan menurut karakteristik mutu ISO/IEC 25010 (International Organization for Standardization, 2011) dan hanya diisi untuk karakteristik yang dibutuhkan (Wazlawick, 2024, hlm. 51), seperti pada Tabel 2.7.

Tabel 2.7 Kebutuhan Nonfungsional

| Kode | Kebutuhan | Karakteristik |
|---|---|---|
| KNF-PRK-01 | Berjalan di Odoo 17 Community tanpa OpenEduCat dan tanpa addon Enterprise | *Compatibility* |
| KNF-PRK-02 | Hak akses berbasis grup pengguna; dosen dan asisten hanya mengakses data kelasnya | *Security* |
| KNF-PRK-03 | Data per praktikan tidak disimpan: presensi berupa jumlah; penilaian berupa tautan dan rekap kelengkapan per kelas; tanpa NIM, nama, atau nilai individu | *Security* |
| KNF-PRK-04 | Respons survei anonim | *Security* |
| KNF-PRK-05 | Identitas sesi tidak diketik ulang oleh pengisi jurnal | *Usability* |
| KNF-PRK-06 | Validasi masukan mencegah jam tidak valid dan laporan ganda | *Usability* |
| KNF-PRK-07 | Rekaman bukti tidak dapat dihapus; setiap koreksi tercatat | *Security* |
| KNF-PRK-08 | Model memakai pewarisan (*inheritance*) dari *mixin* bersama dan addon bawaan | *Maintainability* |
| KNF-PRK-09 | Modul lain dapat merujuk Sesi tanpa menambah *field* ke Sesi | *Maintainability* |
| KNF-PRK-10 | Tanpa integrasi langsung dengan SIAKAD, LeADS, dan SIMPEL; data masuk lewat impor berkas dan tautan | *Compatibility* |
| KNF-PRK-11 | Antarmuka berbahasa Indonesia | *Usability* |
| KNF-PRK-12 | Ambang durasi, batas hari pengisian jurnal, dan sah tidaknya sesi daring dapat diubah KaLab | *Portability* |
| KNF-PRK-13 | Jadwal periode dan laporan bukti diterbitkan sebagai PDF | *Usability* |
| KNF-PRK-14 | Jurnal sesi dapat diisi dari peramban ponsel | *Usability* |
| KNF-PRK-15 | Data uji fiktif; data nyata hanya dikutip sebagai angka agregat | *Security* |

Setiap kriteria instrumen harus memiliki kebutuhan yang membuktikannya, seperti pada Tabel 2.8.

Tabel 2.8 Keterlacakan Kriteria Instrumen ke Kebutuhan

| Indikator | Kriteria | Kebutuhan (KF-PRK-) |
|---|---|---|
| PKG-15 | C1 jadwal sah dan dipublikasikan | 06, 07, 45 |
| PKG-15 | C2 tanpa bentrok | 04, 08, 09, 10, 11 |
| PKG-15 | C3 sesuai kapasitas | 01, 05 |
| PKG-15 | C4 modul berlaku sebelum sesi | 12, 13, 14 |
| PKG-16 | S1–S4 | 15, 16, 17, 18 |
| PKG-17 | B1–B3 | 12, 16, 19, 20 |
| PKG-18 | C1–C5 | 22–28, 43, 53, 54 |
| PKG-19 | P1–P4 | 12, 31, 40, 55 |
| PKG-20 | K1–K4 | 33–38, 41 |
| Semua | Persentase, kriteria tertinggi, laporan bukti | 39–42, 44 |

### 2.2.4 Metode Pengembangan dan Perancangan

Metode pengembangan sistem mengikuti kesepakatan kelompok dan arahan pembimbing. Naskah Bab I versi sebelumnya menyebut metode *agile*, tetapi metode ini belum ditetapkan bersama pembimbing **[KONFIRMASI pembimbing: metode pengembangan, seragam untuk satu kelompok]**. Penulis mengusulkan pengembangan bertahap per area, dimulai dari jadwal dan sesi karena Sesi menjadi dasar bagi area lain dan bagi modul anggota lain **[USULAN PENULIS]**.

Metode perancangan mengikuti analisis dan desain berorientasi objek Wazlawick (2024), yang memakai UML dan memisahkan pemahaman bisnis, kebutuhan, dan desain. Setiap langkah pada Tabel 2.9 memakai hasil langkah sebelumnya, sehingga setiap kelas pada rancangan akhir dapat ditelusuri ke proses bisnis dan kriteria instrumen. Operasi sistem yang diturunkan dari alur *use case* tetap disusun sebagai bahan kerja untuk menentukan *method*, tetapi *system sequence diagram* tidak disajikan sesuai kesepakatan kelompok.

Tabel 2.9 Langkah Perancangan

| No | Langkah | Hasil | Tempat |
|---|---|---|---|
| 1 | Analisis indikator | Kriteria, bukti, data, dan pembagi per PKG | Lampiran |
| 2 | Studi dokumen | Temuan kondisi saat ini | 2.1 |
| 3 | Kontrak data bersama | Master, Sesi, dan *mixin* yang dipakai bersama modul lain | 2.3.1 |
| 4 | Kebutuhan sistem | Kebutuhan fungsional dan nonfungsional | 2.2.3 |
| 5 | Proses bisnis | Diagram aktivitas dan diagram mesin status | 2.3.2 |
| 6 | *Use case* | Diagram *use case* dan deskripsinya | 2.3.3 |
| 7 | *Expanded use case* | Alur utama, varian, eksepsi, dan aturan bisnis | 2.3.4 |
| 8 | *Conceptual model* | Konsep, atribut, dan asosiasi tanpa unsur teknologi | 2.3.5 |
| 9 | *Design class diagram* | Model Odoo dengan *method*, tipe *field*, dan pewarisan | 2.3.6 |

### 2.2.5 Platform dan Modul yang Diperluas

Sistem dibangun di atas Odoo 17 Community berlisensi LGPL-3 dan memperluas tiga addon bawaan: `hr` untuk data pegawai dan jabatan, sehingga dosen, laboran, dan asisten dicatat sebagai pegawai dan hak memutuskan ditentukan oleh jabatan; `mail` untuk riwayat perubahan dan notifikasi; serta `survey` untuk survei kepuasan, karena sudah menyediakan formulir publik, respons anonim, dan rekap jawaban, sehingga modul ini cukup menambahkan aspek, populasi, target respons, dan penetapan. OpenEduCat tidak dipakai agar addon inti cukup bergantung pada `hr` dan `mail` dan data mahasiswa tidak perlu disimpan di sistem laboratorium.

## 2.3 Rancangan Proyek

Rancangan disusun dengan pendekatan berorientasi objek menggunakan *Unified Modeling Language* (UML) mengikuti urutan pada Tabel 2.9, diawali arsitektur dan batas modul, sehingga setiap elemen rancangan dapat ditelusuri kembali ke proses dan kriteria Instrumen Monev yang menjadi dasarnya.

### 2.3.1 Arsitektur dan Batas Modul

Setiap anggota kelompok memegang satu modul fungsional yang diwujudkan sebagai satu addon Odoo, sedangkan data yang dipakai lebih dari satu modul ditempatkan di addon inti `labfik_core`. Penulis memegang modul Pelaksanaan Praktikum (`labfik_praktikum`). Addon inti dan *mixin* bersama dirancang dalam modul Tata Kelola, sedangkan Mata Kuliah, Kelas, dan Sesi diusulkan penulis ke addon inti **[KONFIRMASI kelompok: penempatan `labfik_core`]**. Modul ini hanya mengubah data miliknya sendiri; data addon inti atau modul lain hanya dibaca, dan perubahan pada addon inti diajukan sebagai usulan kepada pemiliknya. Susunan addon dan pembagian tanggung jawab data ditunjukkan pada Tabel 2.10.

Tabel 2.10 Susunan Addon dan Pembagian Tanggung Jawab Data

| Addon (pemilik; bergantung pada) | Data | Peran modul ini |
|---|---|---|
| `hr`, `mail` (Odoo 17 Community) | Data pegawai dan jabatan, riwayat perubahan, notifikasi | Memakai melalui addon inti |
| `survey` (Odoo 17 Community) | Formulir survei publik, respons anonim, rekap jawaban | Memperluas |
| `labfik_core` (bersama; `hr`, `mail`) | Periode, Ruang Lab, Personel (`hr.employee`), Jabatan (`hr.job`) | Membaca |
| | Mata Kuliah, Kelas (diusulkan penulis) | Mengisi melalui impor jadwal dan «CRUDL» |
| | Sesi (diusulkan penulis) | Membangkitkan, mengubah status, dan memperluas dengan *field* hitung |
| | Bahan, Alat (Alat diisi modul Aset, kelompok lain) | Membaca untuk butir bahan dan peringatan alat |
| | *Mixin* pengesahan, rekaman bukti, dan kriteria (dirancang modul Tata Kelola) | Mewarisi |
| Modul Tata Kelola | Pengesahan dokumen dan riwayatnya | Memakai alurnya untuk Penetapan Jadwal |
| `labfik_sdm` (modul SDM, anggota lain; `labfik_core`) | Penugasan asisten per kelas dan laboran per ruang | Membaca untuk penanda petugas |
| `labfik_praktikum` (modul ini; `labfik_core`, `labfik_sdm`, `survey`) | Penetapan Jadwal, Pengajuan, Versi Modul, Pemeriksaan Kesiapan, Jurnal Sesi, Penilaian Kelas, Survei, Evaluasi Survei, status monev | Membuat, mengubah, dan membaca |

Sesi menjadi titik temu antarmodul: modul ini membangkitkannya, sedangkan modul lain merujuknya tanpa menambahkan *field* (KNF-PRK-09). Jadwal fakultas, LeADS, dan SIMPEL tidak diintegrasikan langsung; jadwal masuk melalui impor berkas, sedangkan penilaian dan presensi rinci masuk sebagai tautan (KNF-PRK-10).

### 2.3.2 Proses Bisnis

Pemodelan proses bisnis bertujuan memahami lingkungan tempat sistem dipakai, masalahnya, dan perbaikan yang dapat diberikan sistem, sehingga kebutuhan dapat diturunkan darinya (Wazlawick, 2024, hlm. 27). Diagram aktivitas UML dipakai untuk proses yang melibatkan lebih dari satu aktor dan bercabang (Wazlawick, 2024, hlm. 26), dengan satu lajur (*swimlane*) per aktor ditambah lajur Sistem. Tugas dibedakan menjadi «user» yang dikerjakan aktor dengan sistem, «service» yang dikerjakan sistem secara otomatis, dan «manual» yang dikerjakan di luar sistem (Wazlawick, 2024, hlm. 29–30); tugas yang memanggil diagram aktivitas lain diberi stereotipe «call behavior», kondisi percabangan ditulis dalam kurung siku, dan simbol jam pasir menandai tugas yang menunggu waktu.

Diagram mesin status menggambarkan status sebuah objek bisnis dan peristiwa yang memindahkannya (Wazlawick, 2024, hlm. 36), dengan transisi berpola `peristiwa [kondisi] / efek` (Wazlawick, 2024, hlm. 36–37). Keadaan yang dapat dihitung dari data lain, misalnya "sudah dipublikasikan" atau "terlewat", diperlakukan sebagai atribut turunan yang hanya dapat dibaca, bukan status tersendiri (Wazlawick, 2024, hlm. 126), sehingga jumlah status tetap sedikit dan sama dengan yang dipakai modul lain.

Modul ini memiliki lima diagram aktivitas, yaitu A1 persiapan jadwal dan modul, A2 pemakaian laboratorium, A3 pelaksanaan sesi, A4 perubahan sesi, dan A5 survei kepuasan, serta tiga diagram mesin status, yaitu S1 sesi, S2 pengajuan, dan S3 survei kepuasan. Data yang hanya dikelola tanpa alur bertahap, seperti mata kuliah dan kelas, tidak digambarkan. Penilaian individual (PKG-19) juga tidak memiliki diagram aktivitas, karena penilaian dikerjakan dosen di LeADS dan sistem hanya mencatat tautan bukti dan rekap kelengkapan per kelas dalam satu langkah.

#### 2.3.2.1 Diagram Aktivitas Persiapan Jadwal dan Modul

Sebelum semester dimulai, jadwal sesi praktikum disusun dan disahkan, dan modul praktikum yang berlaku diterbitkan, seperti pada Gambar 2.1.

> [Gambar 2.1 Diagram Aktivitas Persiapan Jadwal dan Modul] `activity-state-praktikum.drawio`, halaman "Activity TO-BE (1-5) - Persiapan Jadwal dan Modul"
>
> Sumber: Rancangan penulis (2026), berkas `activity-state-praktikum.drawio`

Persiapan berjalan dalam dua jalur paralel. Pada jalur pertama, Tim Jadwal Fakultas mengirimkan berkas jadwal kelas di luar sistem; laboran melengkapi kolom ruang sesuai pemetaan kelas ke ruang oleh laboratorium, lalu mengimpornya. Sistem membangkitkan sesi bertanggal dan memeriksa bentrok ruang; bila bentrok, laboran menyampaikannya kepada fakultas dan alur kembali ke penyusunan jadwal. Bila tidak, sistem memeriksa kapasitas ruang terhadap jumlah mahasiswa, lalu laboran menyusun penetapan jadwal periode yang disahkan KaLab **[ASUMSI: pejabat pengesah belum ditetapkan; dapat diganti melalui data wewenang tanpa mengubah rancangan]** melalui alur pengesahan modul Tata Kelola yang dipanggil dengan «call behavior». Setelah disahkan, sistem mencatat tanggal publikasi dan seluruh sesi periode itu terbaca sudah dipublikasikan. Pada jalur kedua, dosen koordinator mata kuliah menerbitkan versi modul berisi berkas, rubrik, daftar perangkat lunak, daftar bahan, dan catatan revisi untuk versi kedua dan seterusnya; penerbitan ini sekaligus persetujuan modul, dan versi sebelumnya ditandai diganti. Diagram ini menghasilkan bukti PKG-15: jadwal disahkan dan dipublikasikan sebelum sesi (C1), tanpa bentrok ruang (C2), sesuai kapasitas (C3), dan modul berlaku tersedia sebelum sesi (C4).

#### 2.3.2.2 Diagram Aktivitas Pemakaian Laboratorium

Pemakaian ruang laboratorium di luar praktikum terjadwal perlu tercatat dan disetujui agar tidak bentrok, seperti pada Gambar 2.2.

> [Gambar 2.2 Diagram Aktivitas Pemakaian Laboratorium] `activity-state-praktikum.drawio`, halaman "Activity TO-BE (2-5) - Pemakaian Lab"
>
> Sumber: Rancangan penulis (2026), berkas `activity-state-praktikum.drawio`

Pengguna laboratorium tanpa akun menyampaikan permintaan, misalnya melalui formulir peminjaman ruang di situs FIK, lalu laboran mencatatnya beserta jumlah peserta dan kebutuhan fasilitas. Kelebihan kapasitas hanya diberi peringatan. Sistem memeriksa bentrok dengan sesi praktikum dan pemakaian lain yang disetujui; bila bentrok, laboran mengubah waktunya, dan bila tidak, KaLab diberi notifikasi. KaLab menyetujui atau menolak; persetujuan disertai pemeriksaan bentrok ulang karena pengajuan lain mungkin sudah disetujui lebih dahulu, sedangkan penolakan wajib beralasan dan penolakan karena bentrok ditandai tersendiri. Bila disetujui, jadwal terpadu ruang diperbarui, lalu laboran menyampaikan keputusan kepada pengguna. Diagram ini mendukung PKG-15 C2: jadwal terpadu memuat praktikum dan kegiatan lain dalam satu tampilan (bukti 1 instrumen), dan penolakan karena bentrok menjadi rekaman konflik yang tertangani (bukti 5 instrumen).

#### 2.3.2.3 Diagram Aktivitas Pelaksanaan Sesi

Satu sesi praktikum, mulai dari pemeriksaan kesiapan sampai pelaporan sesudah sesi, digambarkan pada Gambar 2.3.

> [Gambar 2.3 Diagram Aktivitas Pelaksanaan Sesi] `activity-state-praktikum.drawio`, halaman "Activity TO-BE (3-5) - Pelaksanaan Sesi"
>
> Sumber: Rancangan penulis (2026), berkas `activity-state-praktikum.drawio`

Sebelum jam mulai, laboran memulai pemeriksaan kesiapan. Sistem membuat butir dari kategori tetap (stasiun kerja, jaringan, listrik, proyektor dan audio) dan dari kebutuhan perangkat lunak serta bahan pada versi modul yang berlaku; bila data alat ruang tersedia di master bersama, alat yang tidak tersedia ditampilkan sebagai peringatan dan jumlah komputer tersedia menjadi isian awal. Laboran mengisi hasil setiap butir; penggantian bahan disetujui dosen kelas terlebih dahulu. Bila keputusannya tunda, laboran mengajukan perubahan sesi dengan memanggil A4, dan penundaan berlaku setelah KaLab menyetujuinya. Bila siap, praktikum dilaksanakan di luar sistem.

Sesudah sesi, Pengisi Jurnal, yaitu aktor abstrak yang diperankan asisten atau dosen yang hadir, atau petugas yang ditunjuk untuk kelas tanpa asisten, mengisi jurnal, presensi petugas, dan *log book*, lalu mengirimkannya. Sistem memvalidasi jurnal, misalnya jam selesai setelah jam mulai dan satu jurnal per sesi. Dosen kelas memeriksa jurnal: bila sesuai, ia memverifikasinya dan sesi menjadi Terlaksana; bila ganda atau tidak sesuai, jurnal dikembalikan dengan alasan untuk diperbaiki dan dikirim ulang, tanpa dihapus dan dengan setiap pengembalian tercatat. Jurnal yang dikirim dosen kelas itu sendiri langsung terverifikasi. Diagram ini menghasilkan bukti PKG-16 S1–S4, PKG-17 B1–B3 (hanya untuk sesi yang modulnya memakai bahan), dan PKG-18 C1–C5.

#### 2.3.2.4 Diagram Aktivitas Perubahan Sesi

Jadwal sesi berlaku tetap kecuali ada perubahan yang diajukan dan disetujui, baik dari keputusan tunda pada pemeriksaan kesiapan maupun dari dosen pengampu yang memindahkan jadwal atau mengubah sesi menjadi daring, seperti pada Gambar 2.4.

> [Gambar 2.4 Diagram Aktivitas Perubahan Sesi] `activity-state-praktikum.drawio`, halaman "Activity TO-BE (4-5) - Perubahan Sesi"
>
> Sumber: Rancangan penulis (2026), berkas `activity-state-praktikum.drawio`

Pengaju (dosen pengampu, Pengisi Jurnal, atau laboran) mengajukan perubahan, dan KaLab diberi notifikasi lalu menolak atau menyetujuinya. Untuk perubahan dengan sesi pengganti, sistem memeriksa bentrok pada waktu pengganti, KaLab menentukan waktu lain bila bentrok, lalu sistem membangkitkan sesi pengganti yang merujuk sesi asal. Untuk perubahan tanpa pengganti, sesi dibatalkan atau tetap dilaksanakan secara daring. Sistem lalu mengubah status sesi asal dan memberi tahu pengaju. Dengan alur ini, sesi yang diganti dapat ditelusuri ke penggantinya dan sesi yang dibatalkan memiliki keputusan tercatat, yang keduanya dibutuhkan untuk menghitung keterlaksanaan PKG-18.

#### 2.3.2.5 Diagram Aktivitas Survei Kepuasan

Survei kepuasan dilaksanakan sekali setiap periode dan dilanjutkan dengan evaluasi serta rencana tindak lanjut, seperti pada Gambar 2.5.

> [Gambar 2.5 Diagram Aktivitas Survei Kepuasan] `activity-state-praktikum.drawio`, halaman "Activity TO-BE (5-5) - Survei Kepuasan"
>
> Sumber: Rancangan penulis (2026), berkas `activity-state-praktikum.drawio`

KaLab menyusun lalu menetapkan survei periode. Sistem memeriksa kelengkapannya, yaitu enam aspek instrumen, butir terbuka, dan target jumlah responden, dan mengembalikan survei yang belum lengkap. Survei yang ditetapkan menunggu tanggal buka, diisi responden selama dibuka, dan direkap per aspek setelah tanggal tutup. KaLab mencatat evaluasi dan rencana tindak lanjut sehingga kriteria K1–K3 diperbarui; pada periode berikutnya, setelah survei periode itu dianalisis, KaLab menilai efektivitas tindak lanjut sebelumnya sehingga K4 diperbarui. Sistem hanya menunjukkan kriteria tertinggi yang datanya lengkap; skor akhir tetap ditetapkan penilai monev.

#### 2.3.2.6 Diagram Mesin Status Sesi

Sesi adalah objek utama modul ini dan dipakai pula oleh modul lain, misalnya modul SDM untuk penugasan petugas per sesi. Statusnya digambarkan pada Gambar 2.6.

> [Gambar 2.6 Diagram Mesin Status Sesi] `activity-state-praktikum.drawio`, halaman "State Machine TO-BE (1-3) - Sesi"
>
> Sumber: Rancangan penulis (2026), berkas `activity-state-praktikum.drawio`

Sesi hanya memiliki tiga status, yaitu Terjadwal, Terlaksana, dan Batal, sesuai kontrak data bersama agar sama dengan status yang dibaca modul SDM. Sesi Terjadwal dibangkitkan dari jadwal kelas (A1) atau sebagai pengganti (A4). Sesi menjadi Terlaksana ketika jurnalnya diverifikasi dosen kelas, atau dikirim dosen kelas itu sendiri, dengan syarat jadwal periodenya sudah dipublikasikan; jurnal yang baru dikirim belum dihitung terlaksana. Sesi menjadi Batal ketika perubahan sesi disetujui, dengan maupun tanpa pengganti, sedangkan perubahan ke moda daring hanya memperbarui moda. Sesi Terjadwal hanya dapat dihapus melalui impor ulang, bila jadwal periodenya tidak sedang diajukan atau disahkan dan sesi belum memiliki jurnal.

Keadaan lain dihitung dari data: sesi sudah dipublikasikan bila penetapan jadwalnya disahkan, ditunda bila ada pengajuan perubahan yang belum diputuskan, terlewat bila tanggalnya lewat tanpa jurnal, dan diganti bila dirujuk sesi lain sebagai sesi asal. Karena itu, pencabutan jadwal atau penolakan perubahan tidak perlu mengubah status sesi. Agar tidak ada perpindahan yang terlewat, setiap pasangan status diperiksa dalam tabel status × transisi (Wazlawick, 2024, hlm. 37–38) pada Tabel 2.11, dan setiap sel kosong ditanyakan apakah perpindahannya mungkin terjadi.

Tabel 2.11 Tabel Status × Transisi Sesi

| Dari \ Ke | Terjadwal | Terlaksana | Batal |
|---|---|---|---|
| (awal) | bangkitkan; bangkitkan pengganti | — | — |
| Terjadwal | perubahan disetujui [daring] / ubah moda | verifikasi jurnal [jurnal valid ∧ sudah dipublikasikan] | perubahan disetujui [dengan pengganti atau batal] |
| Terlaksana | tidak diizinkan: jurnal yang sudah diverifikasi hanya dikoreksi dengan jejak, tanpa mengubah status sesi | — | — |
| Batal | tidak diizinkan: dibuat pengajuan baru untuk sesi pengganti | — | — |

#### 2.3.2.7 Diagram Mesin Status Pengajuan

Pengajuan pemakaian laboratorium (A2) dan perubahan sesi (A4) memiliki pola persetujuan yang sama, sehingga digambarkan dalam satu diagram pada Gambar 2.7.

> [Gambar 2.7 Diagram Mesin Status Pengajuan] `activity-state-praktikum.drawio`, halaman "State Machine TO-BE (2-3) - Pengajuan Pemakaian dan Perubahan"
>
> Sumber: Rancangan penulis (2026), berkas `activity-state-praktikum.drawio`

Pengajuan dimulai dengan status Diajukan; pengajuan pemakaian laboratorium hanya dapat dibuat bila waktunya tidak bentrok. Pengajuan menjadi Disetujui bila disetujui KaLab sebagai pejabat berwenang dan tetap tidak bentrok saat diputuskan, dengan efek jadwal terpadu diperbarui atau sesi diubah sesuai Gambar 2.6; menjadi Ditolak bila ditolak dengan alasan; atau menjadi Ditarik bila pengaju menariknya sebelum diputuskan. Transisi tarik kembali ditemukan melalui tabel status × transisi dan ditandai bintang (\*). Ketiganya adalah status akhir; pengajuan yang ditolak tidak diajukan ulang, tetapi dibuat pengajuan baru agar riwayat penolakannya tetap ada. Diagram tunggal ini diwujudkan sebagai satu kelas induk bersama pada subbab 2.3.6, sehingga aturan persetujuan cukup ditulis sekali.

#### 2.3.2.8 Diagram Mesin Status Survei Kepuasan

Status survei kepuasan berkaitan langsung dengan kriteria berurutan K1–K4 PKG-20, seperti pada Gambar 2.8.

> [Gambar 2.8 Diagram Mesin Status Survei Kepuasan] `activity-state-praktikum.drawio`, halaman "State Machine TO-BE (3-3) - Survei Kepuasan"
>
> Sumber: Rancangan penulis (2026), berkas `activity-state-praktikum.drawio`

Survei dibuat berstatus Draf dan menjadi Ditetapkan bila mencakup enam aspek, memiliki butir terbuka dan target respons, serta ditetapkan pejabat berwenang; pada titik ini data K1 dan K2 lengkap. Sebelum tanggal buka, penetapan masih dapat dibatalkan sehingga survei kembali Draf (transisi bertanda bintang hasil tabel status × transisi). Setelah tanggal tutup, KaLab mencatat evaluasi dan rencana tindak lanjut sehingga survei menjadi Dievaluasi dan K3 lengkap. Survei menjadi Siklus Selesai setelah efektivitas seluruh tindak lanjutnya dinilai pada periode berikutnya, dan K4 lengkap. Keadaan belum dibuka, sedang dibuka, atau sudah ditutup dihitung dari tanggal buka dan tutup, bukan disimpan sebagai status.

### 2.3.3 *Use Case*

*Use case* sistem adalah satu proses yang dikerjakan aktor dengan sistem dalam satu sesi kerja dan menghasilkan hasil yang utuh bagi aktor tersebut (Wazlawick, 2024, hlm. 43), sehingga langkah seperti "masuk ke sistem" bukan *use case*. *Use case* modul ini diturunkan dari tugas «user» pada diagram aktivitas (Wazlawick, 2024, hlm. 50) dan peristiwa pengubah status pada diagram mesin status (Wazlawick, 2024, hlm. 51). Tugas berurutan oleh satu aktor tanpa jeda digabung menjadi satu *use case*, sedangkan tugas yang dapat dikerjakan pada hari lain atau oleh aktor lain dipisah. *Use case* yang hanya mengelola data diberi stereotipe «CRUDL» (*create, retrieve, update, delete, list*) dan yang hanya menampilkan data diberi «report». Relasi «include» dan «extend» tidak dipakai, karena setiap *use case* berdiri sendiri dan urutannya sudah digambarkan pada diagram aktivitas.

Aktor adalah peran yang berinteraksi langsung dengan sistem, bukan jabatan atau profil keamanan (Wazlawick, 2024, hlm. 42). Aktor modul ini ditunjukkan pada Tabel 2.12; *use case* yang dikerjakan setiap aktor terlihat pada Gambar 2.9–2.11 dan Tabel 2.13–2.14.

Tabel 2.12 Deskripsi Aktor

| No | Aktor | Deskripsi |
|---|---|---|
| 1 | *Petugas Praktikum* (aktor abstrak) | Orang yang bertugas pada satu sesi; diperankan Asisten, Dosen, atau Laboran |
| 2 | Asisten | Asisten praktikum; mewarisi *use case* Petugas Praktikum untuk kelas yang diasistensi |
| 3 | Dosen | Dosen koordinator mata kuliah atau dosen kelas; mewarisi *use case* Petugas Praktikum |
| 4 | Laboran | Laboran atau teknisi; mewarisi *use case* Petugas Praktikum. Hak aksesnya dapat diberikan kepada admin atau sekretariat laboratorium **[KONFIRMASI]** |
| 5 | KaLab | Kepala Laboratorium; pemegang wewenang keputusan, survei, dan status monev |
| 6 | Responden | Praktikan, dosen, asisten, atau pengguna ruang yang menjadi sasaran survei; mengisi survei tanpa akun dan tanpa nama |

Pengguna laboratorium di luar praktikum bukan aktor karena tidak memiliki akun; permintaannya dicatat laboran. Tim jadwal fakultas, pejabat penanda tangan, penilai monev, serta LeADS, SIAKAD, dan SIMPEL juga bukan aktor karena tidak berinteraksi langsung dengan sistem. Tidak ada aktor penjadwal waktu, karena keadaan yang bergantung pada waktu, seperti sesi terlewat atau survei sedang dibuka, dihitung saat dibaca.

Diagram *use case* dibagi menjadi tiga halaman menurut area, dimulai dari Gambar 2.9.

> [Gambar 2.9 Diagram *Use Case* Jadwal, Modul, dan Pemakaian Laboratorium] `use-case-praktikum.drawio`, halaman "UC TO-BE (1-3) - Jadwal, Modul, dan Pemakaian Lab"
>
> Sumber: Rancangan penulis (2026), berkas `use-case-praktikum.drawio`

Gambar 2.9 memuat paket Jadwal (UC-PRK-01–04 dan 10), Modul (UC-PRK-05–06), dan Pemakaian Lab (UC-PRK-07–09). Laboran mengelola mata kuliah dan kelas, mengimpor jadwal yang sekaligus membangkitkan sesi, dan menyusun penetapan jadwal; laporan jadwal yang memuat jadwal terpadu dan rekaman konflik dapat dilihat Laboran, KaLab, dan Petugas Praktikum. Pengajuan dan pengesahan penetapan jadwal memakai *use case* pengesahan dokumen modul Tata Kelola (Ajukan, Terbitkan Dokumen Resmi, Unggah Dokumen Bertanda Tangan, Kembalikan, Sahkan, dan Cabut Dokumen), sehingga tidak dibuat ulang.

> [Gambar 2.10 Diagram *Use Case* Kesiapan dan Pelaksanaan Sesi] `use-case-praktikum.drawio`, halaman "UC TO-BE (2-3) - Pelaksanaan Sesi"
>
> Sumber: Rancangan penulis (2026), berkas `use-case-praktikum.drawio`

Gambar 2.10 memuat paket Kesiapan (UC-PRK-11–12) dan Pelaksanaan Sesi (UC-PRK-13–16 dan 29). Keputusan tunda pada pemeriksaan kesiapan tidak dihubungkan dengan «include», karena pengajuan perubahan (UC-PRK-14) adalah *use case* tersendiri yang juga dapat dilakukan tanpa pemeriksaan kesiapan. Bagian kanan diagram menunjukkan hierarki aktor: Asisten, Dosen, dan Laboran adalah turunan Petugas Praktikum, sehingga ketiganya dapat mengerjakan seluruh *use case* Petugas Praktikum.

> [Gambar 2.11 Diagram *Use Case* Penilaian, Kepuasan, dan Status Monev] `use-case-praktikum.drawio`, halaman "UC TO-BE (3-3) - Penilaian, Kepuasan, dan Status Monev"
>
> Sumber: Rancangan penulis (2026), berkas `use-case-praktikum.drawio`

Gambar 2.11 memuat paket Penilaian Individual (UC-PRK-17), Kepuasan Pengguna (UC-PRK-19–25), dan Status Monev (UC-PRK-26–28). Impor nilai per praktikan (UC-PRK-18) dihapus karena nilai individu tidak disalin ke sistem laboratorium, dan nomornya tidak dipakai ulang. Secara keseluruhan terdapat 28 *use case*: 25 lapis Inti dan 3 lapis Pelengkap (UC-PRK-09, 16, dan 21). Deskripsi *use case* selain «CRUDL» dan «report» ditunjukkan pada Tabel 2.13; kolom Aturan merujuk kode aturan bisnis pada subbab 2.3.4.

Tabel 2.13 Deskripsi *Use Case*

| *Use case* | Tujuan | Aktor | Prakondisi | Pascakondisi | Aturan |
|---|---|---|---|---|---|
| UC-PRK-03 Impor Jadwal Kelas | Membangkitkan sesi bertanggal semua kelas satu periode dari berkas jadwal fakultas | Laboran | Periode, ruang, dan dosen terdaftar | Mata kuliah dan kelas baru tercatat; 16 sesi Terjadwal per kelas; peringatan kapasitas tercatat | AB-PRK-01–04 |
| UC-PRK-04 Susun Penetapan Jadwal | Menyiapkan dokumen jadwal periode untuk disahkan | Laboran | Ada sesi untuk periode itu | Penetapan jadwal berstatus Draf; selanjutnya diajukan dan disahkan melalui *use case* Tata Kelola | AB-PRK-05 |
| UC-PRK-05 Terbitkan Versi Modul | Menyediakan modul berlaku dan disetujui sebelum sesi | Dosen (koordinator mata kuliah) | Dosen menjadi koordinator mata kuliah itu pada periode tersebut | Versi baru berlaku; versi lama Diganti | AB-PRK-07–09 |
| UC-PRK-06 Baca Modul Berlaku | Membaca modul berlaku untuk mata kuliah yang diampu atau diasistensi | Petugas Praktikum | — | Tidak ada perubahan data | — |
| UC-PRK-07 Ajukan Pemakaian Lab | Mencatat permintaan pemakaian ruang di luar praktikum | Laboran | — | Pengajuan Diajukan; KaLab diberi tahu | AB-PRK-01 |
| UC-PRK-08 Putuskan Pemakaian Lab | Menyetujui atau menolak pemakaian ruang | KaLab | Ada pengajuan Diajukan | Pengajuan Disetujui dan masuk jadwal terpadu, atau Ditolak dengan alasan | AB-PRK-01, 10 |
| UC-PRK-09 Tarik Pengajuan | Membatalkan pengajuan sebelum diputuskan | Petugas Praktikum | Ada pengajuan Diajukan oleh aktor | Pengajuan Ditarik | AB-PRK-11 |
| UC-PRK-11 Periksa Kesiapan Sesi | Menyatakan alat, perangkat lunak, utilitas, dan bahan siap sebelum sesi | Laboran | Ada sesi yang sudah dipublikasikan hari itu | Pemeriksaan tercatat dengan butir dan keputusan | AB-PRK-13–16 |
| UC-PRK-12 Setujui Substitusi Bahan | Mengesahkan bahan pengganti | Dosen | Ada butir bahan yang diganti pada kelas yang diampu | Penggantian disetujui | AB-PRK-16 |
| UC-PRK-13 Kirim Jurnal Sesi | Merekam pelaksanaan sesi | Petugas Praktikum | Ada sesi yang sudah dipublikasikan dan sudah berlangsung | Jurnal Terkirim dan menunggu verifikasi dosen kelas; bila pengisinya dosen kelas, jurnal langsung Diverifikasi dan sesi Terlaksana | AB-PRK-17–21, 35 |
| UC-PRK-14 Ajukan Perubahan Sesi | Meminta sesi dipindah, dijadikan daring, atau dibatalkan | Petugas Praktikum | Ada sesi Terjadwal | Perubahan Diajukan; sesi terbaca ditunda; KaLab diberi tahu | AB-PRK-12 |
| UC-PRK-15 Putuskan Perubahan Sesi | Memutuskan perubahan dan membangkitkan sesi pengganti | KaLab | Ada perubahan Diajukan | Perubahan Disetujui atau Ditolak; bila disetujui, sesi asal Batal dengan sesi pengganti, Batal tanpa pengganti, atau tetap Terjadwal bermoda daring | AB-PRK-01, 10, 12 |
| UC-PRK-29 Verifikasi Jurnal Sesi | Memastikan jurnal sesuai pelaksanaan sebelum sesi dihitung terlaksana | Dosen (dosen kelas) | Ada jurnal Terkirim untuk sesi kelas yang diampu | Jurnal Diverifikasi dan sesi Terlaksana; atau jurnal dikembalikan ke Draf dengan alasan | AB-PRK-35 |
| UC-PRK-17 Catat Penilaian Kelas | Menautkan bukti penilaian individual kelas; sebagai pelengkap, melampirkan rekap kelengkapan per kelas | Dosen, Laboran | Kelas terdaftar | Penilaian kelas tercatat dengan tautan LeADS, dan rekap kelengkapan bila ada | AB-PRK-23, 36 |
| UC-PRK-19 Susun Survei Kepuasan | Menyusun survei periode | KaLab | Periode terdaftar | Survei Draf dengan butir beraspek | — |
| UC-PRK-20 Tetapkan Survei Kepuasan | Menetapkan survei sebelum dibuka | KaLab | Ada survei Draf | Survei Ditetapkan; tautan pengisian tersedia | AB-PRK-26 |
| UC-PRK-21 Batalkan Penetapan Survei | Mengembalikan survei ke Draf | KaLab | Survei Ditetapkan dan belum dibuka | Survei Draf | AB-PRK-27 |
| UC-PRK-22 Isi Survei Kepuasan | Memberi penilaian kepuasan | Responden | Survei sedang dibuka | Respons anonim tercatat | AB-PRK-28 |
| UC-PRK-23 Catat Evaluasi Survei | Menganalisis hasil dan menetapkan tindak lanjut | KaLab | Survei Ditetapkan dan tanggal tutup sudah lewat | Evaluasi dan rencana tindak lanjut tercatat; survei Dievaluasi | AB-PRK-29 |
| UC-PRK-24 Nilai Efektivitas Tindak Lanjut | Menilai apakah tindak lanjut memperbaiki aspek | KaLab | Survei Dievaluasi dan survei periode berikutnya Dievaluasi | Setiap tindak lanjut memiliki penilaian efektivitas; survei Siklus Selesai | AB-PRK-30 |
| UC-PRK-27 Terbitkan Laporan Bukti | Menghasilkan laporan resmi per indikator untuk penilai | KaLab | — | Laporan bukti periode tersedia | — |

*Use case* «CRUDL» dan «report» memakai satu pola bersama (Wazlawick, 2024, hlm. 101). Pada «CRUDL», aktor menyerahkan, memilih, mengubah, menghapus, atau menyaring data, dan sistem menampilkan hasilnya; penghapusan ditolak bila data masih dirujuk data lain. Pada «report», aktor menyerahkan saringan laporan dan sistem menampilkan isinya tanpa mengubah data. *Use case* yang mengikuti pola tersebut ditunjukkan pada Tabel 2.14.

Tabel 2.14 *Use Case* «CRUDL» dan «report»

| *Use case* | Stereotipe | Isi |
|---|---|---|
| UC-PRK-01 Kelola Mata Kuliah | «CRUDL» | Kode (unik), nama, program studi |
| UC-PRK-02 Kelola Kelas | «CRUDL» | Mata kuliah, periode, nama kelas, jumlah mahasiswa, dosen |
| UC-PRK-28 Kelola Pengaturan Praktikum | «CRUDL» | Ambang durasi minimal, batas hari pengisian jurnal, sah tidaknya sesi daring |
| UC-PRK-10 Lihat Laporan Jadwal | «report» | Jadwal terpadu per ruang dan rekaman konflik |
| UC-PRK-16 Lihat Laporan Pelaksanaan | «report» | Rekap kesiapan per ruang dan keterlaksanaan per kelas |
| UC-PRK-25 Lihat Laporan Survei | «report» | Responden, tingkat respons, rerata per aspek, jawaban terbuka, perbandingan antarperiode, tindak lanjut |
| UC-PRK-26 Lihat Status Monev Praktikum | «report» | Persentase PKG-15–18 dengan daftar sesi yang tidak memenuhi, kelas berbukti PKG-19 dan persentase indikatif praktikan lengkap, kriteria tertinggi PKG-20 |

### 2.3.4 *Expanded Use Case* dan Aturan Bisnis

*Expanded use case* merinci *use case* menjadi pasangan langkah aktor dan sistem. Alur utama ditulis lurus tanpa percabangan; pilihan yang sah ditulis sebagai varian dan keadaan yang menghentikan langkah ditulis sebagai eksepsi, masing-masing dengan akhir yang jelas: berhasil, gagal, atau kembali ke langkah tertentu (Wazlawick, 2024, hlm. 91–95). Alur lengkap disusun untuk lima *use case* yang memuat aturan paling banyak dan menjadi sumber bukti utama, yaitu UC-PRK-03, 11, 13, 15, dan 23. Alur UC-PRK-13 ditunjukkan pada Tabel 2.15 sebagai contoh; empat lainnya dimuat di lampiran.

Tabel 2.15 *Expanded Use Case* UC-PRK-13 Kirim Jurnal Sesi

| Langkah | Aktor (Petugas Praktikum) | Sistem |
|---|---|---|
| 1–2 | Meminta daftar sesi kelasnya yang sudah berlangsung dan belum memiliki jurnal terkirim | Menampilkan daftar sesi: mata kuliah, kelas, pertemuan ke-, jenis pertemuan, tanggal, jam rencana, ruang, moda, dan penanda terlewat |
| 3–4 | Memilih satu sesi | Menampilkan identitas sesi, versi modul berlaku, petugas yang ditugaskan (dari modul SDM, bila ada), dan jumlah mahasiswa kelas [E1] |
| 5–6 | Menyerahkan jam mulai dan selesai aktual, topik, versi modul yang dipakai, jumlah praktikan hadir, tautan presensi SIMPEL (opsional), kendala, foto, presensi petugas, dan entri *log book* [V1] | Menampilkan jurnal lengkap beserta penanda petugas yang tidak sesuai penugasan [E2] |
| 7–8 | Mengirim jurnal | Menampilkan jurnal Terkirim yang menunggu verifikasi dosen kelas, waktu kirim, dan penanda terlambat bila ada [V2] [E3] |
| V1 | Menyimpan isian sebagai draf | Menampilkan jurnal berstatus draf; *use case* berhasil dan dapat dilanjutkan dari langkah 5 |
| V2 | Pengisi adalah dosen kelas sesi itu | Menampilkan jurnal Diverifikasi dan sesi berstatus Terlaksana; *use case* berhasil |
| E1 | Sesi tidak Terjadwal, belum dipublikasikan, belum berlangsung, atau sudah memiliki jurnal Terkirim atau Diverifikasi (AB-PRK-17) | Menampilkan alasannya; *use case* gagal |
| E2 | Jam selesai tidak setelah jam mulai (AB-PRK-18) | Menampilkan jam yang bermasalah; kembali ke langkah 5 |
| E3 | Isian wajib belum lengkap (AB-PRK-19) | Menampilkan bagian yang kurang; kembali ke langkah 5 |

Data yang sudah ada di sistem, seperti identitas sesi dan versi modul berlaku, ditampilkan sistem dan tidak diketik ulang (KNF-PRK-05). Jurnal yang dikembalikan dosen kelas melalui UC-PRK-29 kembali ke Draf beserta alasannya, lalu diperbaiki dan dikirim ulang melalui alur yang sama.

Setiap eksepsi merujuk satu aturan bisnis, yaitu ketentuan yang harus dipenuhi agar *use case* dapat diselesaikan dan yang, bila dilanggar, membuat sistem menolak atau mengembalikan masukan aktor (Wazlawick, 2024, hlm. 91–95). Aturan disusun dari kriteria instrumen dan rincian alur, lalu diberi kode AB-PRK agar dapat dirujuk dari *use case*, rancangan kelas, dan skenario pengujian, seperti pada Tabel 2.16. Aturan pengesahan jadwal tidak ditulis ulang karena memakai aturan pengesahan dokumen modul Tata Kelola.

Tabel 2.16 Katalog Aturan Bisnis

| Kode | Aturan | Dasar |
|---|---|---|
| **Jadwal dan sesi** | | |
| AB-PRK-01 | Dua sesi luring yang Terjadwal, atau sesi luring dan pemakaian laboratorium yang Disetujui, tidak boleh memakai ruang yang sama pada waktu yang beririsan. Sesi daring tidak memakai ruang | PKG-15 C2 |
| AB-PRK-02 | Satu sesi asli untuk setiap pasangan kelas dan pertemuan. Setiap kelas dibangkitkan 16 pertemuan; pertemuan 8 berjenis UTS dan pertemuan 16 berjenis UAS | Kontrak Core |
| AB-PRK-03 | Bila jumlah mahasiswa kelas melebihi kapasitas ruang, sistem memberi peringatan; sesi tetap tersimpan tetapi tidak memenuhi C3. Peringatan yang sama berlaku bila jumlah peserta pemakaian laboratorium melebihi kapasitas ruang | PKG-15 C3 |
| AB-PRK-04 | Impor jadwal hanya dapat dilakukan selama periode itu tidak memiliki penetapan jadwal yang Diajukan atau Disahkan; sesi yang sudah memiliki jurnal tidak diganti | PKG-15 C1 |
| AB-PRK-05 | Paling banyak satu penetapan jadwal aktif per periode; penetapan hanya dapat diajukan bila setiap kelas periode itu memiliki sesi | PKG-15 C1 |
| AB-PRK-06 | Sesi terbaca sudah dipublikasikan bila penetapan jadwal periodenya Disahkan; tanggal publikasi sama dengan tanggal pengesahan | PKG-15 C1 |
| **Versi modul** | | |
| AB-PRK-07 | Hanya satu versi berlaku per mata kuliah per periode; versi lama menjadi Diganti saat versi baru terbit | PKG-15 C4 |
| AB-PRK-08 | Versi modul hanya dapat terbit bila memiliki berkas atau tautan LeADS dan nomor versi yang unik; versi kedua dan seterusnya wajib memiliki catatan revisi | PKG-15 C4, PKG-19 P2 |
| AB-PRK-09 | Versi modul diterbitkan dosen koordinator mata kuliah, atau dosen kelas bila koordinator belum tercatat; penerbit dan tanggal terbit menjadi catatan persetujuan modul | KNF-PRK-02, arahan KaLab |
| **Pengajuan** | | |
| AB-PRK-10 | Pengajuan diputuskan oleh pemegang wewenang, yaitu KaLab; penolakan wajib disertai alasan | Keputusan modul |
| AB-PRK-11 | Pengajuan hanya dapat ditarik oleh pengaju selama berstatus Diajukan | Tabel status × transisi |
| AB-PRK-12 | Perubahan hanya untuk sesi Terjadwal; perubahan berjenis pindah wajib menyertakan usulan waktu dan ruang pengganti yang memenuhi AB-PRK-01 | PKG-18 C2 |
| **Kesiapan** | | |
| AB-PRK-13 | Satu pemeriksaan kesiapan per sesi yang sudah dipublikasikan; pemeriksaan yang dicatat pada atau setelah jam mulai tetap tersimpan tetapi tidak memenuhi S1 | PKG-16 S1 |
| AB-PRK-14 | Butir perangkat lunak dan bahan dibentuk dari versi modul berlaku; perangkat lunak berbayar wajib bertanda lisensi sah; data alat bersama hanya menjadi peringatan dan isian awal | PKG-16 S2–S3, PKG-17 B1 |
| AB-PRK-15 | Keputusan siap hanya bila tidak ada butir bermasalah | PKG-16 S4 |
| AB-PRK-16 | Penggantian bahan wajib mencatat bahan pengganti dan alasan, dan baru sah setelah disetujui dosen kelas | PKG-17 B3 |
| **Pelaksanaan sesi** | | |
| AB-PRK-17 | Jurnal hanya untuk sesi Terjadwal yang sudah dipublikasikan dan sudah berlangsung; satu jurnal per sesi, dan jurnal yang dikembalikan diperbaiki, bukan dibuat baru | PKG-18 C1 |
| AB-PRK-18 | Jam selesai aktual harus setelah jam mulai aktual | PKG-18 C3 |
| AB-PRK-19 | Jurnal hanya dapat dikirim bila ada presensi dosen dan laboran, jumlah praktikan hadir, versi modul yang dipakai, dan minimal satu entri *log book*; presensi asisten wajib bila sesi berasisten | PKG-18 C4–C5 |
| AB-PRK-20 | Petugas hadir yang tidak ada di penugasan, atau ditugaskan tetapi tidak hadir, hanya ditandai | Pelengkap |
| AB-PRK-21 | Jurnal yang dikirim melewati batas hari setelah sesi ditandai terlambat | Pelengkap |
| AB-PRK-22 | Sesi memenuhi PKG-18 bila durasi aktual tidak kurang dari ambang; sesi daring hanya sah bila pengaturan mengizinkan; sesi yang diganti memenuhi bila penggantinya terlaksana sebelum periode berakhir | PKG-18 C2–C3 |
| AB-PRK-35 | Jurnal Terkirim diverifikasi atau dikembalikan oleh dosen kelas sesi itu; pengembalian wajib beralasan, jurnal kembali ke Draf dan riwayatnya tercatat; jurnal yang dikirim dosen kelas sendiri langsung Diverifikasi; sesi menjadi Terlaksana hanya saat jurnal Diverifikasi | PKG-18 C1, arahan KaLab |
| **Penilaian** | | |
| AB-PRK-23 | Satu penilaian kelas per kelas, dengan tautan LeADS wajib | PKG-19 |
| AB-PRK-24, 25 | Dihapus bersama impor nilai, karena nilai individu tidak disalin ke sistem laboratorium; nomornya tidak dipakai ulang | — |
| AB-PRK-36 | Rekap kelengkapan penilaian per kelas berisi berkas rekap dan jumlah praktikan yang dinilai lengkap (dinilai individual dengan rubrik, ada umpan balik, dan diremediasi bila perlu), dengan jumlah lengkap tidak melebihi jumlah mahasiswa kelas; rekap tidak memuat NIM, nama, atau nilai individu | PKG-19 P1–P4, KNF-PRK-03 |
| **Kepuasan** | | |
| AB-PRK-26 | Survei hanya dapat ditetapkan bila keenam aspek memiliki butir, ada butir terbuka, populasi dan target respons terisi, tanggal buka setelah tanggal penetapan, tanggal tutup setelah tanggal buka, dan penetap berwenang | PKG-20 K1–K2 |
| AB-PRK-27 | Penetapan survei hanya dapat dibatalkan sebelum tanggal buka | Tabel status × transisi |
| AB-PRK-28 | Respons anonim dan hanya diterima selama survei dibuka | PKG-20 K3 |
| AB-PRK-29 | Evaluasi hanya dicatat setelah tanggal tutup, satu per survei; setiap tindak lanjut wajib memiliki aspek, tindakan, penanggung jawab, dan tenggat | PKG-20 K3–K4 |
| AB-PRK-30 | Efektivitas tindak lanjut hanya dinilai bila survei periode berikutnya sudah dievaluasi | PKG-20 K4 |
| **Umum dan status monev** | | |
| AB-PRK-31 | Rekaman bukti tidak dapat dihapus, hanya dikoreksi dengan jejak; master hanya dapat dihapus bila belum dirujuk sesi | KNF-PRK-07 |
| AB-PRK-32 | Persentase PKG-15–18 per periode sama dengan jumlah sesi yang memenuhi dibagi jumlah sesi pembagi; PKG-17 dinyatakan tidak berlaku bila tidak ada sesi berbahan | PKG-15–18 |
| AB-PRK-33 | Persentase PKG-19 sama dengan jumlah kelas yang memiliki tautan penilaian dan rubrik dibagi seluruh kelas periode; bila ada rekap kelengkapan, sistem juga menampilkan persentase indikatif praktikan lengkap; skor ditetapkan penilai | PKG-19 |
| AB-PRK-34 | Kriteria tertinggi PKG-20 adalah kriteria K1–K4 tertinggi yang datanya lengkap secara berurutan; skor akhir ditetapkan penilai | PKG-20 |

Setiap kriteria instrumen memiliki sedikitnya satu aturan bisnis yang dapat diuji, sehingga katalog ini menjadi dasar skenario pengujian pada subbab 2.4.

### 2.3.5 *Conceptual Model*

*Conceptual model* menggambarkan informasi yang harus disimpan sistem, berupa konsep, atribut, dan asosiasi, tanpa *method* dan tanpa unsur teknologi (Wazlawick, 2024). Atribut hanya bertipe sederhana, dan hubungan antarkonsep selalu digambarkan sebagai asosiasi bernama peran dengan multiplisitas di kedua ujungnya. Atribut turunan diberi garis miring (`/`), misalnya `/is_terpublikasi`, agar nilainya tidak disimpan dua kali. Data yang baru muncul ketika status berubah, seperti keputusan pengajuan, pengiriman jurnal, atau pemeriksaan jurnal, dimodelkan sebagai konsep kejadian tersendiri, bukan atribut opsional. Model dibagi menjadi empat halaman (Gambar 2.12–2.15), dan konsep utamanya diringkas pada Tabel 2.17.

> [Gambar 2.12 *Conceptual Model* Jadwal, Sesi, dan Pengajuan] `conceptual-model-praktikum.drawio`, halaman "CM TO-BE (1-4) - Jadwal, Sesi, dan Pengajuan"
>
> Sumber: Rancangan penulis (2026), berkas `conceptual-model-praktikum.drawio`

Pada Gambar 2.12, Mata Kuliah dan Kelas adalah master bersama, sedangkan Sesi adalah satu-satunya transaksi bersama dengan tiga status tersimpan dan beberapa atribut turunan. Penetapan Jadwal adalah turunan konsep Dokumen Disahkan milik modul Tata Kelola, sehingga status dan riwayat pengesahannya tidak digambar ulang. Pemakaian Lab dan Perubahan Sesi adalah turunan konsep abstrak Pengajuan karena mengikuti diagram mesin status yang sama; Keputusan Pengajuan dan Penarikan adalah konsep kejadian, dan Usulan Pengganti dipisah karena hanya ada untuk perubahan berjenis pindah. Kelebihan kapasitas pemakaian laboratorium dihitung sebagai atribut turunan dari jumlah peserta.

> [Gambar 2.13 *Conceptual Model* Versi Modul dan Kesiapan Sesi] `conceptual-model-praktikum.drawio`, halaman "CM TO-BE (2-4) - Versi Modul dan Kesiapan Sesi"
>
> Sumber: Rancangan penulis (2026), berkas `conceptual-model-praktikum.drawio`

Pada Gambar 2.13, Versi Modul memiliki bagian Kebutuhan Software dan Kebutuhan Bahan, dan Kebutuhan Bahan merujuk master Bahan bersama. Pemeriksaan Kesiapan, paling banyak satu per sesi, terdiri atas Butir Pemeriksaan abstrak dengan empat turunan (utilitas, stasiun kerja, *software*, dan bahan) karena setiap kategori memiliki atribut sendiri. Substitusi Bahan dan Persetujuan Substitusi adalah konsep kejadian, sedangkan Alat hanya dibaca untuk peringatan alat yang tidak tersedia.

> [Gambar 2.14 *Conceptual Model* Pelaksanaan Sesi dan Penilaian] `conceptual-model-praktikum.drawio`, halaman "CM TO-BE (3-4) - Pelaksanaan Sesi dan Penilaian"
>
> Sumber: Rancangan penulis (2026), berkas `conceptual-model-praktikum.drawio`

Pada Gambar 2.14, Jurnal Sesi terdiri atas Presensi Petugas dan Entri *Log Book* yang berurutan. Pengiriman Jurnal dimodelkan sebagai konsep kejadian berurutan karena jurnal yang dikembalikan dapat dikirim lebih dari sekali, dan setiap pengiriman memiliki paling banyak satu Pemeriksaan Jurnal yang mencatat waktu, hasil, alasan, dan pemeriksanya, sehingga pengembalian berulang tetap tertelusur; status jurnal diturunkan dari kejadian terakhir. Petugas yang ditugaskan dibaca dari modul SDM sebagai asosiasi turunan. Penilaian Kelas menyimpan tautan LeADS dan, sebagai pelengkap, berkas rekap serta jumlah praktikan yang dinilai lengkap, tanpa data per praktikan. Pengaturan Praktikum adalah konsep tunggal (*singleton*).

> [Gambar 2.15 *Conceptual Model* Survei Kepuasan Pengguna] `conceptual-model-praktikum.drawio`, halaman "CM TO-BE (4-4) - Survei Kepuasan Pengguna"
>
> Sumber: Rancangan penulis (2026), berkas `conceptual-model-praktikum.drawio`

Pada Gambar 2.15, Respons survei tidak berasosiasi dengan personel, sehingga anonimitas responden dijamin oleh struktur model, bukan oleh pemeriksaan. Evaluasi Survei terdiri atas Kesimpulan Aspek dan Rencana Tindak Lanjut, sedangkan Penetapan Survei dan Penilaian Efektivitas adalah konsep kejadian.

Tabel 2.17 Konsep Utama *Conceptual Model*

| Konsep | Jenis | Atribut konseptual utama | Relasi dan kardinalitas |
|---|---|---|---|
| Mata Kuliah | Master (Core) | kode «unique», nama, prodi, semester | memiliki Kelas 0..*; memiliki Versi Modul 0..* |
| Kelas | Master (Core) | nama, jumlah_mahasiswa | Mata Kuliah 1; dosen 1..*; Sesi 0..*; Penilaian Kelas 0..1 |
| Sesi | Transaksi (Core) | pertemuan_ke, jenis_pertemuan, moda, tanggal, jam, status; /is_terpublikasi, /is_ditunda, /is_terlewat | Kelas 1; Ruang 0..1; sesi_asal 0..1; Pemeriksaan Kesiapan 0..1; Jurnal Sesi 0..1 |
| Penetapan Jadwal | Transaksi (turunan Dokumen Disahkan) | /tanggal_publikasi, /jumlah_sesi | Periode 1 (satu per periode) |
| Pengajuan (abstrak) | Transaksi | tanggal_ajukan, /status | pengaju 1; Keputusan Pengajuan 0..1; Penarikan 0..1 |
| Pemakaian Lab, Perubahan Sesi | Turunan Pengajuan | keperluan, jam, jumlah_peserta, kebutuhan_fasilitas, /melebihi_kapasitas / jenis, alasan | Ruang 1 / Sesi 1; Usulan Pengganti 0..1 |
| Versi Modul | Transaksi | nomor_versi, berkas, tautan_leads, rubrik, catatan_revisi, tanggal_terbit, status | Mata Kuliah 1; Periode 1; Kebutuhan Software 0..*; Kebutuhan Bahan 0..* |
| Pemeriksaan Kesiapan | Transaksi (rekaman bukti) | waktu_periksa, keputusan, /tepat_waktu | Sesi 1; Butir Pemeriksaan 1..* |
| Jurnal Sesi | Transaksi (rekaman bukti) | jam_aktual, topik, jumlah_hadir, kendala, /status | Sesi 1; Versi Modul 1; Presensi Petugas 1..*; Entri *Log Book* 1..*; Pengiriman Jurnal 0..* (berurutan) |
| Pengiriman Jurnal, Pemeriksaan Jurnal | Kejadian | waktu / waktu, hasil, alasan | Jurnal Sesi 1, pengirim 1 / Pengiriman Jurnal 1, pemeriksa 1 |
| Penilaian Kelas | Transaksi (rekaman bukti) | tautan_leads, berkas_rekap, jumlah_lengkap, /ada_rubrik, /berbukti, /persen_lengkap | Kelas 1 |
| Survei | Transaksi | judul, jenis_responden, populasi, target_response_rate, masa_buka; /response_rate, /kriteria_tertinggi | Butir Survei 1..*; Respons 0..*; Evaluasi Survei 0..1 |
| Evaluasi Survei | Transaksi (rekaman bukti) | — | Kesimpulan Aspek 1..*; Rencana Tindak Lanjut 1..* |
| Pengaturan Praktikum | «singleton» | ambang_durasi, batas_hari_jurnal, sesi_daring_sah | — |

Status indikator monev tidak dijadikan konsep karena merupakan hasil hitung dari atribut turunan pada Sesi, Penilaian Kelas, dan Survei. Kelengkapan model diperiksa dengan memastikan setiap data yang dikirim atau dibaca melalui operasi sistem memiliki tempat pada model ini.

### 2.3.6 *Design Class Diagram*

*Design class diagram* disusun dari model konseptual dengan menambahkan *method*, memberi arah asosiasi, merinci tipe atribut, dan mengubah struktur bila diperlukan platform (Wazlawick, 2024, hlm. 277), dengan tanggung jawab diberikan kepada kelas yang memegang datanya (Wazlawick, 2024, hlm. 276). Setiap kelas diwujudkan sebagai model Odoo, asosiasi sebagai *field* relasi (Many2one, One2many, Many2many), dan aturan bisnis sebagai validasi (*constraint*), *field* hitung (*compute*), atau *method*.

Pewarisan (*inheritance*) dipakai dengan dua cara. Pertama, perilaku yang sama ditulis sekali sebagai *mixin*, yaitu model abstrak (*AbstractModel*) tanpa tabel sendiri yang diwarisi model lain melalui `_inherit`. Kedua, model bawaan Odoo atau model bersama diperluas dengan `_inherit` tanpa membuat model baru. Modul ini memakai tiga *mixin* bersama, yaitu `labfik.approval.mixin` untuk dokumen yang disahkan, `labfik.evidence.mixin` untuk rekaman bukti yang tidak boleh dihapus, dan `labfik.criteria.mixin` untuk indikator berkriteria K1–K4, ditambah `labfik.praktikum.pengajuan.mixin` milik modul ini.

Jenis kelas dibedakan dengan stereotipe: «AbstractModel» bernama miring untuk *mixin*, «Odoo» untuk model bawaan, «Core» untuk model bersama, dan «SDM» untuk model modul SDM; model baru modul ini tanpa stereotipe. Kepala kelas memuat nama teknis, nama yang mudah dibaca beserta label [M] master atau [T] transaksi, dan `{inherit: …}` bila mewarisi *mixin*; *field* warisan tidak ditulis ulang. Tanda `+` menandai *method* publik, `#` *method* internal, «override» *method* bawaan yang diganti, dan {hook} *method* yang diisi model turunan. Daftar model ditunjukkan pada Tabel 2.18.

Tabel 2.18 Daftar Model

| Model | Mewarisi | Label | Halaman |
|---|---|---|---|
| `labfik.mata.kuliah`, `labfik.kelas` | — (model bersama, diisi modul ini) | [M] | DCD-1 |
| `labfik.sesi` | Model bersama; diperluas dengan `_inherit` di modul ini | [T] | DCD-1 |
| `labfik.praktikum.jadwal` | `labfik.approval.mixin` | [T] | DCD-1 |
| `labfik.praktikum.impor.jadwal` (+ `.baris`) | *TransientModel* | *wizard* | DCD-1 |
| `labfik.praktikum.pengajuan.mixin` | *AbstractModel*, `mail.thread` | — | DCD-2 |
| `labfik.praktikum.pemakaian` | `labfik.praktikum.pengajuan.mixin` | [T] | DCD-2 |
| `labfik.praktikum.perubahan` | `labfik.praktikum.pengajuan.mixin` | [T] | DCD-2 |
| `labfik.praktikum.modul` (+ `.software`, `.bahan`) | `mail.thread` | [T] | DCD-3 |
| `labfik.praktikum.kesiapan` (+ `.butir`) | `labfik.evidence.mixin` | [T] | DCD-3 |
| `labfik.praktikum.jurnal` (+ `.petugas`, `.logbook`, `.riwayat`) | `labfik.evidence.mixin` | [T] | DCD-4 |
| `labfik.praktikum.penilaian` | `labfik.evidence.mixin` | [T] | DCD-4 |
| `res.config.settings` | Diperluas dengan `_inherit` | — | DCD-4 |
| `survey.survey`, `survey.question` | Diperluas dengan `_inherit`; `survey.survey` juga mewarisi `labfik.criteria.mixin` | [T] | DCD-5 |
| `labfik.praktikum.evaluasi.survei` (+ `.kesimpulan`, `.rtl`) | `labfik.evidence.mixin` | [T] | DCD-5 |
| `labfik.praktikum.monev` | *AbstractModel* (layanan hitung tanpa tabel) | [R] | DCD-5 |

> [Gambar 2.16 *Design Class Diagram* Jadwal dan Sesi] `class-praktikum.drawio`, halaman "DCD TO-BE (1-5) - Jadwal dan Sesi"
>
> Sumber: Rancangan penulis (2026), berkas `class-praktikum.drawio`

Pada Gambar 2.16, Sesi di addon inti hanya menyimpan data yang dibutuhkan semua modul: kelas, pertemuan ke-, jenis pertemuan, moda, tanggal, jam, ruang, status, dan sesi asal. Modul ini memperluasnya dengan `_inherit` untuk menambahkan *field* hitung, seperti `is_terpublikasi`, `is_ditunda`, `is_terlewat`, dan `melebihi_kapasitas`, serta *method* `cari_bentrok()` yang dipakai bersama oleh impor jadwal, pemakaian laboratorium, dan perubahan sesi, sehingga addon inti tidak bergantung pada modul mana pun. Penetapan Jadwal mewarisi `labfik.approval.mixin`, sehingga pengajuan, pengunggahan berkas bertanda tangan, pengesahan, pencabutan, dan riwayatnya tidak ditulis ulang; modul ini cukup mengisi *hook* pemeriksaan bahwa setiap kelas periode itu memiliki sesi. Impor Jadwal adalah *TransientModel* untuk pratinjau sebelum sesi dibangkitkan.

> [Gambar 2.17 *Design Class Diagram* Pengajuan] `class-praktikum.drawio`, halaman "DCD TO-BE (2-5) - Pengajuan"
>
> Sumber: Rancangan penulis (2026), berkas `class-praktikum.drawio`

Pada Gambar 2.17, pemakaian laboratorium dan perubahan sesi mewarisi `labfik.praktikum.pengajuan.mixin` sesuai satu diagram mesin status pada Gambar 2.7. *Mixin* ini memuat status, pengaju, pemutus, tanggal keputusan, alasan penolakan, dan tanda penolakan karena bentrok. Urutan keputusan ditulis sekali sebagai *Template Method* `action_putuskan()`, yaitu *method* yang menetapkan urutan langkah baku dan menyerahkan langkah yang berbeda kepada *method* *hook* model turunan (Gamma et al., 1994): memeriksa status Diajukan, memeriksa wewenang pemutus melalui jabatannya, mewajibkan alasan bila ditolak, menjalankan `_sebelum_disetujui()`, mencatat keputusan, menjalankan `_efek_disetujui()`, dan mengirim notifikasi. Karena model turunan tidak menulis ulang `action_putuskan()`, pemeriksaan wewenang tidak dapat terlewat. Isi *hook* ditunjukkan pada Tabel 2.19.

Tabel 2.19 Isi *Hook* Pengajuan

| Model | Jenis pengajuan | `_sebelum_disetujui()` | `_efek_disetujui()` |
|---|---|---|---|
| `labfik.praktikum.pemakaian` | Pemakaian laboratorium | Tidak ada bentrok dengan sesi luring dan pemakaian lain yang disetujui | — (masuk jadwal terpadu melalui statusnya) |
| `labfik.praktikum.perubahan` | Perubahan sesi | Sesi asal masih Terjadwal; untuk pindah, waktu pengganti tidak bentrok | Pindah: membangkitkan sesi pengganti dan membatalkan sesi asal. Daring: mengubah moda. Batal: membatalkan sesi asal |

> [Gambar 2.18 *Design Class Diagram* Versi Modul dan Kesiapan] `class-praktikum.drawio`, halaman "DCD TO-BE (3-5) - Versi Modul dan Kesiapan"
>
> Sumber: Rancangan penulis (2026), berkas `class-praktikum.drawio`

Pada Gambar 2.18, *method* `get_berlaku()` mengembalikan versi modul yang berlaku untuk satu mata kuliah pada tanggal tertentu dan dipakai oleh pemeriksaan kesiapan, jurnal, dan penilaian. Penerbit versi diperiksa melalui `_cek_koordinator()`, dan versi kedua dan seterusnya wajib memiliki catatan revisi. Pemeriksaan Kesiapan mewarisi `labfik.evidence.mixin`, sehingga tanggal, pelapor, bukti, dan larangan penghapusan diperoleh dari *mixin*. Butir pemeriksaan dirancang sebagai satu model dengan atribut kategori, bukan empat model terpisah, karena seluruh butir diisi pada satu formulir; isian per kategori dijaga validasi `_cek_isian_kategori()`. Master Alat hanya dibaca untuk menampilkan alat yang tidak tersedia dan jumlah komputer tersedia sebagai isian awal.

> [Gambar 2.19 *Design Class Diagram* Jurnal, Penilaian, dan Pengaturan] `class-praktikum.drawio`, halaman "DCD TO-BE (4-5) - Jurnal, Penilaian, Pengaturan"
>
> Sumber: Rancangan penulis (2026), berkas `class-praktikum.drawio`

Pada Gambar 2.19, Jurnal Sesi mewarisi `labfik.evidence.mixin` dan memiliki tabel anak presensi petugas, yang dicocokkan dengan penugasan modul SDM untuk menandai petugas yang tidak sesuai, serta entri *log book*. Jurnal berstatus draf, terkirim, atau diverifikasi. `action_kirim()` memeriksa sesi dan kelengkapan isian, mencatat waktu kirim dan riwayat, dan langsung memverifikasi bila pengirimnya dosen kelas sesi itu. `action_verifikasi()` hanya dapat dijalankan dosen kelas dan memanggil `_tandai_terlaksana()` pada Sesi, sehingga menjadi satu-satunya jalan bagi sesi untuk berstatus Terlaksana, sedangkan `action_kembalikan(alasan)` mewajibkan alasan dan mengembalikan jurnal ke draf. Setiap pengiriman, verifikasi, dan pengembalian dicatat pada model log `labfik.praktikum.jurnal.riwayat`. Polanya serupa dengan riwayat pengesahan pada `labfik.approval.mixin`, tetapi *mixin* itu tidak dipakai karena pemeriksa jurnal ditentukan per sesi, yaitu dosen kelasnya, bukan oleh jabatan. Persentase kelengkapan pada Penilaian Kelas dihitung dari jumlah praktikan lengkap dibagi jumlah mahasiswa kelas, dan pengaturan modul memperluas `res.config.settings`, cara baku Odoo untuk menyimpan satu set nilai pengaturan.

> [Gambar 2.20 *Design Class Diagram* Survei dan Status Monev] `class-praktikum.drawio`, halaman "DCD TO-BE (5-5) - Survei dan Status Monev"
>
> Sumber: Rancangan penulis (2026), berkas `class-praktikum.drawio`

Pada Gambar 2.20, survei memperluas `survey.survey` dan sekaligus mewarisi `labfik.criteria.mixin`. Dari addon `survey` diperoleh formulir publik, respons anonim, dan penyimpanan jawaban tanpa perluasan; dari *mixin* diperoleh atribut hitung `kriteria_tertinggi` dan *method* `get_kriteria()`, sedangkan survei cukup mengisi empat *method* abstrak `_cek_k1()` sampai `_cek_k4()` sesuai kriteria PKG-20. Ini contoh polimorfisme: *mixin* yang sama dapat dipakai modul lain untuk indikator K1–K4 dengan isi pemeriksaan berbeda. Butir survei memperluas `survey.question` dengan atribut aspek, dan Evaluasi Survei mewarisi `labfik.evidence.mixin` dengan tabel anak kesimpulan per aspek dan rencana tindak lanjut. Status Monev adalah model abstrak tanpa tabel yang menghitung persentase PKG-15 sampai PKG-19 dan membaca kriteria tertinggi PKG-20 dari rekaman, lalu menerbitkan laporan bukti.

Setiap aturan bisnis pada Tabel 2.16 diwujudkan dalam mekanisme Odoo: keunikan, seperti satu jurnal dan satu pemeriksaan per sesi, dengan `_sql_constraints`; aturan antar-*field*, seperti jam selesai setelah jam mulai, dengan `@api.constrains`; keadaan turunan, seperti sudah dipublikasikan dan persentase indikator, dengan *field* `compute`; dan urutan yang tidak boleh terlewat dengan *Template Method* dan *hook*. Pemetaan lengkapnya dimuat di lampiran.

## 2.4 Rencana Pengujian Proyek

Pengujian dilakukan dengan tiga cara menggunakan data fiktif: pengujian *black box* yang memeriksa setiap fungsi berdasarkan masukan dan keluarannya tanpa melihat kode program (Wazlawick, 2024, hlm. 310), pengujian kecocokan status monev yang membandingkan angka indikator sistem dengan hitungan manual, dan *user acceptance testing* oleh calon pengguna untuk menilai apakah sistem dapat diterima (Wazlawick, 2024, hlm. 307–309).

### 2.4.1 Pengujian *Black Box*

Skenario *black box* diturunkan dari alur utama, varian, dan eksepsi *use case*, dan setiap skenario dikaitkan dengan aturan bisnis yang diujinya. Untuk setiap aturan, sedikitnya satu masukan yang diterima dan satu yang ditolak diuji, sesuai teknik pembagian kelas ekuivalen (Wazlawick, 2024, hlm. 310). Skenario juga mencakup perubahan status (misalnya BB-07, BB-23, BB-30, dan BB-42) dan hak akses (BB-10, BB-14, BB-22, BB-28, BB-36, dan BB-45) yang diturunkan dari grup pengguna dan aturan akses rekaman: dosen dan asisten hanya mengakses data kelasnya, sedangkan keputusan pengajuan dan status monev hanya untuk KaLab. Tabel 2.20 adalah rencana; pengujian belum dilaksanakan.

Tabel 2.20 Skenario Pengujian *Black Box*

| ID | Fitur/Use Case | Skenario Pengujian | Kondisi Awal | Input/Tindakan | Hasil yang Diharapkan |
|---|---|---|---|---|---|
| BB-01 | Impor jadwal (UC-PRK-03) | Impor jadwal valid (AB-PRK-02) | Periode, ruang, dan dosen terdaftar; belum ada penetapan jadwal | Laboran mengimpor berkas jadwal dua kelas dengan ruang yang cukup | 32 sesi Terjadwal dibangkitkan; pertemuan 8 berjenis UTS dan pertemuan 16 berjenis UAS |
| BB-02 | Impor jadwal (UC-PRK-03) | Kapasitas ruang terlampaui (AB-PRK-03) | Ruang berkapasitas 30 | Laboran mengimpor kelas berisi 40 mahasiswa di ruang tersebut | Impor berhasil dengan peringatan kapasitas; sesi kelas itu ditandai tidak memenuhi C3 |
| BB-03 | Impor jadwal (UC-PRK-03) | Bentrok ruang saat impor (AB-PRK-01) | Belum ada sesi pada periode itu | Laboran mengimpor dua kelas luring di ruang, hari, dan jam yang beririsan | Kelas yang bentrok tidak dibangkitkan; pasangan bentrok ditampilkan |
| BB-04 | Impor jadwal (UC-PRK-03) | Periode terkunci (AB-PRK-04) | Penetapan jadwal periode berstatus Diajukan | Laboran mengimpor jadwal untuk periode tersebut | Kelas pada periode itu ditampilkan terkunci dan dilewati |
| BB-05 | Impor jadwal (UC-PRK-03) | Input tidak valid | Periode terdaftar | Laboran mengimpor baris dengan jam selesai sebelum jam mulai, atau ruang yang tidak dikenal | Baris dan kolom bermasalah ditampilkan; tidak ada sesi yang dibangkitkan |
| BB-06 | Penetapan jadwal (UC-PRK-04) | Kelas tanpa sesi (AB-PRK-05) | Ada kelas periode itu yang belum memiliki sesi | Laboran mengajukan penetapan jadwal | Pengajuan ditolak; kelas tanpa sesi ditampilkan |
| BB-07 | Penetapan jadwal (UC-PRK-04) | Perubahan state publikasi (AB-PRK-06) | Penetapan jadwal berstatus Diajukan dengan berkas bertanda tangan | KaLab mengesahkan penetapan, lalu mencabutnya | Setelah disahkan, seluruh sesi periode terbaca sudah dipublikasikan dengan tanggal publikasi sama dengan tanggal sah; setelah dicabut, terbaca belum dipublikasikan |
| BB-08 | Versi modul (UC-PRK-05) | Versi baru menggantikan versi lama (AB-PRK-07) | Versi 1 berlaku | Dosen menerbitkan versi 2 untuk mata kuliah dan periode yang sama | Versi 2 berlaku; versi 1 berstatus Diganti |
| BB-09 | Versi modul (UC-PRK-05) | Input tidak lengkap atau ganda (AB-PRK-08) | Versi 1 berlaku | Dosen menerbitkan versi tanpa berkas dan tanpa tautan, dengan nomor versi yang sudah dipakai, atau tanpa catatan revisi | Penerbitan ditolak |
| BB-10 | Versi modul (UC-PRK-05) | Hak akses dosen (AB-PRK-09) | Dosen bukan koordinator mata kuliah X yang sudah memiliki koordinator | Dosen menerbitkan modul untuk mata kuliah X | Penerbitan ditolak |
| BB-11 | Pemakaian lab (UC-PRK-07) | Bentrok dengan sesi luring (AB-PRK-01) | Ada sesi luring Terjadwal di ruang R | Laboran mencatat pemakaian ruang R pada waktu yang beririsan | Pengajuan ditolak; sesi yang bentrok ditampilkan |
| BB-12 | Pemakaian lab (UC-PRK-07) | Sesi daring tidak memakai ruang (AB-PRK-01) | Sesi di ruang R sudah diubah menjadi daring | Laboran mencatat pemakaian ruang R pada waktu sesi tersebut | Pengajuan diterima |
| BB-13 | Keputusan pemakaian (UC-PRK-08) | Penolakan tanpa alasan (AB-PRK-10) | Ada pengajuan Diajukan | KaLab menolak tanpa mengisi alasan | Penolakan ditolak sistem; alasan diminta |
| BB-14 | Keputusan pemakaian (UC-PRK-08) | Hak akses pemutus (AB-PRK-10) | Ada pengajuan Diajukan | Pengguna tanpa jabatan KaLab, misalnya laboran, memutuskan pengajuan | Keputusan ditolak |
| BB-15 | Tarik pengajuan (UC-PRK-09) | Perubahan state tidak sah (AB-PRK-11) | Pengajuan berstatus Disetujui | Pengaju menarik pengajuan | Penarikan ditolak |
| BB-16 | Kesiapan sesi (UC-PRK-11) | Butir dibentuk dari modul (AB-PRK-14) | Versi modul berlaku mencantumkan dua perangkat lunak dan satu bahan | Laboran membuka pemeriksaan untuk sesi tersebut | Butir kategori tetap, dua butir perangkat lunak, dan satu butir bahan dibuat otomatis |
| BB-17 | Kesiapan sesi (UC-PRK-11) | Pemeriksaan tepat waktu (AB-PRK-13) | Sesi sudah dipublikasikan; jam mulai belum lewat | Laboran mengisi semua butir baik dan menetapkan siap | Pemeriksaan tercatat; sesi memenuhi S1 |
| BB-18 | Kesiapan sesi (UC-PRK-11) | Keputusan tidak sah (AB-PRK-15) | Ada butir bermasalah | Laboran menetapkan keputusan siap | Keputusan ditolak; butir bermasalah ditampilkan |
| BB-19 | Kesiapan sesi (UC-PRK-11) | Substitusi belum disetujui (AB-PRK-16) | Butir bahan diganti dan belum disetujui dosen | Laboran menetapkan keputusan siap | Keputusan ditolak; butir yang menunggu persetujuan ditampilkan |
| BB-20 | Kesiapan sesi (UC-PRK-11) | Pemeriksaan terlambat (AB-PRK-13) | Jam mulai sesi sudah lewat | Laboran mencatat pemeriksaan | Pemeriksaan tersimpan dengan tanda terlambat; sesi tidak memenuhi S1 |
| BB-21 | Kesiapan sesi (UC-PRK-11) | Pemeriksaan ganda (AB-PRK-13) | Sesi sudah memiliki pemeriksaan | Laboran membuat pemeriksaan kedua untuk sesi yang sama | Pemeriksaan yang sudah ada ditampilkan untuk dikoreksi |
| BB-22 | Substitusi bahan (UC-PRK-12) | Hak akses penyetuju (AB-PRK-16) | Ada butir bahan bersubstitusi di kelas A | Dosen yang tidak mengampu kelas A menyetujui substitusi | Persetujuan ditolak |
| BB-23 | Jurnal sesi (UC-PRK-13) | Pengiriman berhasil (AB-PRK-17, 35) | Sesi sudah dipublikasikan dan sudah berlangsung | Asisten mengirim jurnal lengkap | Jurnal Terkirim dan menunggu verifikasi dosen kelas; status sesi tetap Terjadwal |
| BB-24 | Jurnal sesi (UC-PRK-13) | Simpan draf (varian V1) | Sesi sudah berlangsung | Asisten menyimpan isian sebagai draf | Jurnal berstatus draf; sesi tetap Terjadwal |
| BB-25 | Jurnal sesi (UC-PRK-13) | Jam tidak valid (AB-PRK-18) | Sesi sudah berlangsung | Asisten mengisi jam selesai sebelum jam mulai | Pengiriman ditolak; jam bermasalah ditampilkan |
| BB-26 | Jurnal sesi (UC-PRK-13) | Isian wajib kurang (AB-PRK-19) | Sesi sudah berlangsung | Asisten mengirim jurnal tanpa presensi laboran atau tanpa entri *log book* | Pengiriman ditolak; bagian yang kurang ditampilkan |
| BB-27 | Jurnal sesi (UC-PRK-13) | Sesi tidak memenuhi syarat (AB-PRK-17) | Sesi Batal, belum dipublikasikan, atau sudah memiliki jurnal terkirim | Petugas mengirim jurnal untuk sesi tersebut | Pengiriman ditolak dengan alasannya |
| BB-28 | Jurnal sesi (UC-PRK-13) | Hak akses kelas (KNF-PRK-02) | Asisten hanya bertugas di kelas A | Asisten membuka atau mengisi jurnal sesi kelas B | Sesi kelas B tidak tampil dan pengisian ditolak |
| BB-29 | Perubahan sesi (UC-PRK-14) | Pengajuan perubahan (AB-PRK-12) | Sesi Terjadwal | Dosen mengajukan perpindahan dengan usulan waktu dan ruang pengganti | Perubahan Diajukan; sesi terbaca ditunda; KaLab diberi tahu |
| BB-30 | Keputusan perubahan (UC-PRK-15) | Perpindahan disetujui (AB-PRK-12) | Ada perubahan berjenis pindah yang Diajukan; waktu pengganti tidak bentrok | KaLab menyetujui | Sesi asal Batal; sesi pengganti Terjadwal merujuk sesi asal |
| BB-31 | Keputusan perubahan (UC-PRK-15) | Pengganti bentrok (AB-PRK-01) | Waktu pengganti beririsan dengan sesi luring lain | KaLab menyetujui | Keputusan ditolak; sesi atau pemakaian yang bentrok ditampilkan |
| BB-32 | Keputusan perubahan (UC-PRK-15) | Perubahan menjadi daring (AB-PRK-12) | Ada perubahan berjenis daring yang Diajukan | KaLab menyetujui | Sesi tetap Terjadwal dengan moda daring |
| BB-33 | Keputusan perubahan (UC-PRK-15) | Sesi sudah Terlaksana (AB-PRK-12) | Sesi asal sudah Terlaksana | KaLab memutuskan perubahan untuk sesi itu | Keputusan ditolak; status sesi ditampilkan |
| BB-34 | Keputusan perubahan (UC-PRK-15) | Penolakan dengan alasan (AB-PRK-10) | Ada perubahan yang Diajukan | KaLab menolak dengan alasan | Perubahan Ditolak; sesi tidak lagi terbaca ditunda |
| BB-35 | Penilaian kelas (UC-PRK-17) | Input tidak lengkap atau ganda (AB-PRK-23) | Kelas terdaftar | Dosen mencatat penilaian tanpa tautan LeADS, atau mencatat penilaian kedua untuk kelas yang sama | Pencatatan ditolak |
| BB-36 | Verifikasi jurnal (UC-PRK-29) | Pemeriksa dan alasan (AB-PRK-35) | Ada jurnal Terkirim untuk sesi kelas A | Dosen kelas B memverifikasi jurnal tersebut; dosen kelas A mengembalikannya tanpa alasan; dosen kelas A memverifikasinya | Verifikasi oleh dosen kelas B ditolak; pengembalian tanpa alasan ditolak; verifikasi oleh dosen kelas A berhasil, sesi berubah menjadi Terlaksana, dan riwayat tercatat |
| BB-37 | Penetapan survei (UC-PRK-20) | Survei tidak lengkap (AB-PRK-26) | Survei Draf tanpa butir aspek keselamatan atau tanpa target respons | KaLab menetapkan survei | Penetapan ditolak; kekurangan ditampilkan |
| BB-38 | Batalkan penetapan (UC-PRK-21) | Perubahan state tidak sah (AB-PRK-27) | Survei Ditetapkan dan sudah dibuka | KaLab membatalkan penetapan | Pembatalan ditolak |
| BB-39 | Isi survei (UC-PRK-22) | Di luar masa buka (AB-PRK-28) | Survei Ditetapkan | Responden mengisi sebelum tanggal buka atau setelah tanggal tutup | Respons ditolak |
| BB-40 | Isi survei (UC-PRK-22) | Anonimitas respons (AB-PRK-28) | Survei sedang dibuka | Responden mengisi survei melalui tautan tanpa masuk akun | Respons tersimpan tanpa identitas responden |
| BB-41 | Evaluasi survei (UC-PRK-23) | Evaluasi terlalu dini atau tidak lengkap (AB-PRK-29) | Survei Ditetapkan, tanggal tutup belum lewat | KaLab mencatat evaluasi, atau mencatat tindak lanjut tanpa penanggung jawab | Pencatatan ditolak |
| BB-42 | Evaluasi survei (UC-PRK-23) | Perubahan state ke Dievaluasi (AB-PRK-29, 34) | Survei Ditetapkan, tanggal tutup sudah lewat | KaLab mencatat evaluasi lengkap | Survei Dievaluasi; kriteria tertinggi PKG-20 terbaca K3 |
| BB-43 | Efektivitas tindak lanjut (UC-PRK-24) | Survei berikutnya belum dievaluasi (AB-PRK-30) | Survei periode berikutnya belum Dievaluasi | KaLab menilai efektivitas | Penilaian ditolak |
| BB-44 | Rekaman bukti (umum) | Larangan hapus (AB-PRK-31) | Ada jurnal Diverifikasi | Pengguna menghapus jurnal, lalu mengoreksinya | Penghapusan ditolak; koreksi tersimpan beserta riwayatnya |
| BB-45 | Status monev (UC-PRK-26) | Hak akses laporan (KNF-PRK-02) | Pengguna masuk sebagai asisten | Asisten membuka menu status monev | Menu tidak tersedia; akses ditolak |
| BB-46 | Verifikasi jurnal (UC-PRK-29) | Jurnal dikembalikan lalu dikirim ulang (AB-PRK-17, 35) | Jurnal Terkirim | Dosen kelas mengembalikan jurnal dengan alasan; asisten memperbaiki lalu mengirim ulang | Jurnal kembali ke Draf dengan alasan tercatat; setelah dikirim ulang, jurnal Terkirim tanpa membuat jurnal baru; riwayat memuat dua pengiriman dan satu pengembalian |
| BB-47 | Jurnal sesi (UC-PRK-13) | Pengirim dosen kelas (varian V2, AB-PRK-35) | Kelas tanpa asisten; sesi sudah berlangsung | Dosen kelas mengirim jurnal lengkap | Jurnal langsung Diverifikasi; sesi Terlaksana |
| BB-48 | Penilaian kelas (UC-PRK-17) | Rekap kelengkapan tidak valid (AB-PRK-36) | Kelas berisi 30 mahasiswa | Dosen melampirkan rekap dengan jumlah praktikan lengkap 35 | Rekap ditolak; batas jumlah ditampilkan |

### 2.4.2 Pengujian Kecocokan Status Monev

Pengujian ini memastikan angka indikator yang ditampilkan sistem sama dengan hitungan manual pada data uji yang sama. Data uji fiktif disusun untuk satu periode dengan dua kelas, yaitu kelas A berasisten dan kelas B tanpa asisten, masing-masing 16 sesi, seperti pada Tabel 2.21. Angkanya adalah rancangan awal dan akan disesuaikan saat data uji dibuat.

Tabel 2.21 Rancangan Pengujian Kecocokan Status Monev

| Indikator | Data uji | Hasil yang diharapkan |
|---|---|---|
| PKG-15 | 32 sesi pada jadwal yang disahkan dan modul berlaku; kelas B berisi 40 mahasiswa di ruang berkapasitas 30 | 16 dari 32 sesi memenuhi (50%); 16 sesi kelas B tercantum gagal C3 |
| PKG-16 | 31 sesi terlaksana; 28 diperiksa sebelum jam mulai dengan semua butir baik, 2 diperiksa terlambat, 1 tanpa pemeriksaan | 28 dari 31 sesi memenuhi (90,3%); 3 sesi tercantum beserta kriteria yang gagal |
| PKG-17 | Tidak ada modul yang mencantumkan bahan | Dinyatakan tidak berlaku (N/A) |
| PKG-18 | 32 sesi; 30 jurnal diverifikasi dan memenuhi, 1 jurnal diverifikasi dengan durasi di bawah ambang, 1 sesi dengan jurnal Terkirim yang belum diverifikasi | 30 dari 32 sesi memenuhi (93,75%); 2 sesi tercantum gagal C3 dan C1 |
| PKG-19 | Kelas A memiliki tautan LeADS, rubrik, dan rekap 18 dari 20 praktikan lengkap; kelas B memiliki tautan tanpa rubrik dan tanpa rekap | 1 dari 2 kelas berbukti (50%); persentase indikatif praktikan lengkap 90% dari kelas berrekap |
| PKG-20 | Survei ditetapkan lengkap, memiliki respons, evaluasi tercatat, tindak lanjut belum dinilai | Kriteria tertinggi K3 |

Pengujian dinyatakan berhasil bila seluruh angka dan daftar sesi yang tidak memenuhi sama dengan hasil yang diharapkan.

### 2.4.3 *User Acceptance Testing*

*User acceptance testing* dilakukan setelah kedua pengujian di atas selesai dan melibatkan perwakilan setiap aktor, yaitu KaLab, laboran, dosen, dan asisten **[KONFIRMASI: ketersediaan responden]**. Setiap peserta mengerjakan tugas sesuai perannya dengan data fiktif: laboran mengimpor jadwal dan memeriksa kesiapan sesi, asisten atau dosen mengirim jurnal sesi dan mengajukan perubahan, dosen memverifikasi jurnal dan menerbitkan versi modul, dan KaLab memutuskan pengajuan, menetapkan survei, serta membaca status monev. Peserta lalu mengisi kuesioner *System Usability Scale* (SUS) berisi sepuluh pernyataan skala 1–5 yang menghasilkan skor 0–100 (Brooke, 1996) **[KONFIRMASI: instrumen UAT seragam untuk satu kelompok]**, dan catatan kesulitan pada setiap tugas dikumpulkan sebagai bahan perbaikan.

# DAFTAR PUSTAKA

- Aditia, S., Miharja, M. N. D., & Aguswin, A. (2023). Implementasi sistem kehadiran praktikum berbasis QR-code dengan WhatsApp gateway menggunakan metode Rapid Application Development (RAD). *Jurnal Ilmiah Rekayasa dan Manajemen Sistem Informasi, 9*(2), 82–88. https://doi.org/10.24014/rmsi.v9i2.23693
- Aji, H. S. (2024). Sistem informasi penjadwalan praktikum berbasis Android pada Laboratorium Geografi Fakultas Ilmu Sosial Universitas Negeri Semarang. *Indonesian Journal of Laboratory, 7*(2), 59–65. https://doi.org/10.22146/ijl.v5i2.76651 **[VALIDASI: volume 7 tetapi DOI v5i2]**
- Anandar, R. (2026). *Pengembangan modul perencanaan asisten praktikum berbasis Odoo OpenEduCat (Studi kasus: Laboratorium Fakultas Ilmu Komputer UPN "Veteran" Jakarta)*. http://repository.upnvj.ac.id/id/eprint/51635
- Badan Standardisasi Nasional. (2018). *SNI ISO/IEC 17025:2017 Persyaratan umum kompetensi laboratorium pengujian dan laboratorium kalibrasi*. BSN.
- Brooke, J. (1996). SUS: A "quick and dirty" usability scale. Dalam P. W. Jordan, B. Thomas, B. A. Weerdmeester, & I. L. McClelland (Ed.), *Usability evaluation in industry* (hlm. 189–194). Taylor & Francis. **[VALIDASI]**
- Cahyaningrum, D., Sulistyawati, & Sari, H. T. M. (2024). Kepuasan pengguna laboratorium pendidikan. *Jurnal Pengelolaan Laboratorium Pendidikan, 6*(1), 17–23. https://ejournal2.undip.ac.id/index.php/jplp/article/view/17350
- Damanik, B., Alhaq, M. I., Ginting, R. U., & Situmorang, H. (2026). Sistem informasi pemakaian laboratorium komputer. *Jurnal Mahajana Informasi, 11*(1), 7–15. https://doi.org/10.51544/jurnalmi.v11i1.6235
- Gamma, E., Helm, R., Johnson, R., & Vlissides, J. (1994). *Design patterns: Elements of reusable object-oriented software*. Addison-Wesley.
- Hidayati, A., Argianto, & Rini, B. P. (2025). Inovasi sistem penjadwalan laboratorium terpadu melalui aplikasi M-Room berbasis Google Spreadsheet di Poltekkes Kemenkes Jakarta I. *Jurnal Pengelolaan Laboratorium Pendidikan, 7*(2), 139–150. https://ejournal2.undip.ac.id/index.php/jplp/article/view/27113
- International Organization for Standardization. (2011). *ISO/IEC 25010:2011 Systems and software engineering — Systems and software quality requirements and evaluation (SQuaRE) — System and software quality models*. ISO.
- Iswanto, D., & Mulyono, H. B. (2021). Analisis manajemen laboratorium terpadu mikroskopis di Fakultas Kedokteran Universitas Cenderawasih Jayapura Papua (Studi kasus). *Indonesian Journal of Laboratory, 4*(1), 21–29. https://journal.ugm.ac.id/ijl/article/view/65346
- Kementerian Pendidikan Tinggi, Sains, dan Teknologi. (2025). *Peraturan Menteri Pendidikan Tinggi, Sains, dan Teknologi Nomor 39 Tahun 2025 tentang Penjaminan Mutu Pendidikan Tinggi*.
- Nurrohmah, W. M., & Wiratama, J. (2023). Enterprise Resource Planning (ERP) SAP Business One evaluation and improvement recommendation using customized Odoo. *Ultima InfoSys: Jurnal Ilmu Sistem Informasi, 13*(2), 77–84. https://doi.org/10.31937/si.v13i2.2802
- Ulya, D. I., Khair, A., & Amrozi, Y. (2024). A problem of information system integration at a university in Indonesia. *SAINTEKBU*. https://ejournal.unwaha.ac.id/saintek/article/view/838
- Universitas Pembangunan Nasional "Veteran" Jakarta. (2026). *Instrumen Monev Laboratorium UPNVJ 2026 v1.1*. Dokumen internal.
- Warsono, & Mulyono, H. (2022). Sistem informasi manajemen penjadwalan penggunaan laboratorium pada Poltekkes Kemenkes Jambi. *Jurnal Manajemen Sistem Informasi, 7*(1), 40–50. https://ejournal.unama.ac.id/index.php/jurnalmsi/article/view/1077
- Wazlawick, R. S. (2024). *Object-oriented analysis and design for information systems: Agile modeling with BPMN, OCL, IFML, and Python* (2nd ed.). Morgan Kaufmann/Elsevier.
- Wijaya, G. F., Oktadini, N. R., Sevtiyuni, P. E., & Buchari, M. A. (2022). Adoption of SNI ISO/IEC 17025:2017 principles for laboratory management information system development. *Ultima InfoSys: Jurnal Ilmu Sistem Informasi, 13*(1), 37–45. https://doi.org/10.31937/si.v13i1.2678
