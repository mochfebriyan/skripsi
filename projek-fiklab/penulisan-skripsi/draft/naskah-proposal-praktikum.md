<!-- Salinan teks dari Google Docs "Pendahuluan Skripsi Herrens" (sumber yang berlaku): tab "Tab 9" (Bab 1–2), "DAFTAR PUSTAKA", dan "Lampiran". Sampul (nama dan NIM) sengaja tidak disalin. Gambar tidak ikut; [gambar] menandai tempatnya dan sumbernya ada di pemetaan-gambar-bab-ii-praktikum.md. -->

# Naskah Proposal Bab I dan Bab II (Modul Pelaksanaan Praktikum)

25 November 2026 · Herrens · PKG-15, 16, 17, 18, 19, 20
**Status: DRAF.** Masuk proposal. Susunan subbab, tabel, dan diagram mengikuti proposal Febriyan, dengan 2.1 Observasi yang memuat kondisi berjalan (*as-is*); pemetaannya ada di [penyelarasan-febriyan-praktikum.md](penyelarasan-febriyan-praktikum.md). Daftar pustaka dan lampiran berada di tab terpisah. Hasil render: Tab 9 48 halaman (bagian awal 4, Bab 1 5, Bab 2 39), daftar pustaka 2, lampiran 9. Hal yang masih menunggu keputusan dicatat di [final-open-decisions.md](../../skripsi/final-open-decisions.md).

---

**ABSTRAK**  
Laboratorium Fakultas Ilmu Komputer UPN "Veteran" Jakarta (LabFIK) dinilai menggunakan Instrumen Monev Laboratorium UPNVJ 2026 v1.1, yang menuntut setiap sesi praktikum memiliki bukti persiapan, pelaksanaan, dan evaluasi yang dapat ditelusuri. Studi dokumen menunjukkan bahwa praktikum sudah berjalan, tetapi rekamannya tersebar: jadwal sesi bertanggal tidak dipegang laboratorium, modul tidak berversi, kesiapan sarana dicatat sesudah sesi, pelaksanaan hanya dilaporkan asisten untuk honor sehingga kelas tanpa asisten tidak terekam, serta bukti penilaian dan tindak lanjut survei kepuasan tidak tersedia. Penelitian ini merancang modul Odoo 17 Community untuk pelaksanaan praktikum yang mencakup enam indikator, yaitu jadwal dan modul, kesiapan alat dan perangkat lunak, bahan, keterlaksanaan sesi, penilaian individual, dan kepuasan pengguna. Modul dirancang dengan analisis dan perancangan berorientasi objek menggunakan UML, mulai dari proses bisnis, *use case*, dan aturan bisnis sampai *design class diagram* yang memanfaatkan pewarisan dari *mixin* bersama. Sesi bertanggal menjadi pusat pencatatan: jadwal yang diimpor membangkitkan sesi lalu disahkan, laboran memeriksa kesiapannya, petugas yang hadir mengirim jurnal, dan dosen kelas memverifikasinya. Status setiap indikator dihitung atau ditunjukkan dari rekaman tersebut beserta buktinya, sedangkan skor akhir tetap ditetapkan penilai. Pengembangan direncanakan dengan metode *Water-Scrum-Fall* dan diuji melalui pengujian *black box*, pengujian kecocokan status monev, dan *user acceptance testing*.  
**Kata Kunci:** Instrumen Monev, Odoo, Pelaksanaan Praktikum, Sesi Praktikum, UML

***ABSTRACT***  
*The Laboratory of the Faculty of Computer Science, UPN "Veteran" Jakarta (LabFIK), is assessed with the UPNVJ 2026 Laboratory Monitoring and Evaluation Instrument v1.1, which requires every practicum session to have traceable evidence of preparation, execution, and evaluation. A document study shows that practicums already run, but their records are scattered: the laboratory does not hold a dated session schedule, modules are not versioned, readiness is recorded after sessions, execution is reported only by assistants for honorarium, so classes without assistants are not recorded, and evidence of assessment and survey follow-up is unavailable. This research designs an Odoo 17 Community module for practicum execution covering six indicators: schedule and module, equipment and software readiness, materials, session completion, individual assessment, and user satisfaction. The module is designed with object-oriented analysis and design using UML, from business processes, use cases, and business rules to a design class diagram that uses inheritance from shared mixins. The dated session is the center of recording: an imported schedule generates sessions and is then approved, laboratory staff check their readiness, attending staff submit session journals, and class lecturers verify them. The status of each indicator is calculated or shown from these records with its evidence, while the final score remains with the assessor. Development is planned with the Water-Scrum-Fall method and tested through black box testing, monitoring status matching tests, and user acceptance testing.*  
***Keywords:** Monitoring and Evaluation Instrument, Odoo, Practicum Execution, Practicum Session, UML*  
**DAFTAR ISI**  
*Sisipkan daftar isi di sini melalui menu Sisipkan \> Daftar isi.*

# **DAFTAR GAMBAR**

Gambar 2.1 Diagram *Package* *Addon* Modul Pelaksanaan Praktikum  
Gambar 2.2 Metode Pengembangan *Water-Scrum-Fall*  
Gambar 2.3 *Activity Diagram* Persiapan Jadwal dan Modul  
Gambar 2.4 *Activity Diagram* Pemakaian Laboratorium  
Gambar 2.5 *Activity Diagram* Pelaksanaan Sesi  
Gambar 2.6 *Activity Diagram* Perubahan Sesi  
Gambar 2.7 *Activity Diagram* Survei Kepuasan  
Gambar 2.8 *State Machine Diagram* Sesi  
Gambar 2.9 *State Machine Diagram* Pengajuan  
Gambar 2.10 *State Machine Diagram* Survei Kepuasan  
Gambar 2.11 *Use Case Diagram* Jadwal, Modul, dan Pemakaian Laboratorium  
Gambar 2.12 *Use Case Diagram* Kesiapan dan Pelaksanaan Sesi  
Gambar 2.13 *Use Case Diagram* Penilaian, Kepuasan, dan Status Monev  
Gambar 2.14 *Design Class Diagram* *Mixin* dan Pengajuan  
Gambar 2.15 *Design Class Diagram* Jadwal dan Sesi  
Gambar 2.16 *Design Class Diagram* Versi Modul dan Kesiapan  
Gambar 2.17 *Design Class Diagram* Jurnal, Penilaian, dan Pengaturan  
Gambar 2.18 *Design Class Diagram* Survei dan Status Monev  
Gambar 2.19 Tampilan Daftar Kelas  
Gambar 2.20 Tampilan *Kanban* Pemakaian Laboratorium  
Gambar 2.21 Tampilan *Form* Pemeriksaan Kesiapan  
Gambar 2.22 Tampilan *Form* Jurnal Sesi  
Gambar 2.23 Tampilan *Form* Evaluasi Survei  
Gambar 2.24 Tampilan Kalender Sesi  
Gambar 2.25 Tampilan *Pivot* Laporan Pelaksanaan  
Gambar 2.26 Tampilan Laporan Jadwal Terpadu  
Gambar 2.27 Tampilan Laporan Status Monev

# **DAFTAR TABEL**

Tabel 1.1 Jadwal Kegiatan Penelitian  
Tabel 2.1 Dokumen yang Dikaji  
Tabel 2.2 Kesenjangan Kondisi Saat Ini terhadap Instrumen Monev  
Tabel 2.3 Pihak yang Terlibat dalam Pengelolaan Praktikum  
Tabel 2.4 Pemetaan Masalah, Tujuan, dan Fitur  
Tabel 2.5 Ringkasan Kebutuhan Fungsional  
Tabel 2.6 Kebutuhan Nonfungsional  
Tabel 2.7 Pemetaan Kriteria Instrumen ke Kebutuhan Fungsional  
Tabel 2.8 Status × Transisi Sesi  
Tabel 2.9 Aktor Sistem  
Tabel 2.10 Deskripsi *Use Case*  
Tabel 2.11 Katalog Aturan Bisnis  
Tabel 2.12 Pemeriksaan Kriteria Instrumen  
Tabel 2.13 *Mixin* dan Model Turunannya  
Tabel 2.14 Kriteria Keberhasilan Penelitian  
Tabel 2.15 Skenario Pengujian *Black Box*  
Tabel 2.16 Skenario Pengujian Kecocokan Status Monev

# **DAFTAR LAMPIRAN**

Lampiran 1 Daftar Pertanyaan dan Jawaban Tertulis Wawancara Kepala Laboratorium  
Lampiran 2 Daftar Kebutuhan Fungsional  
Lampiran 3 Surat Permohonan Riset

# **BAB 1\. PENDAHULUAN**

## **1.1.	Latar Belakang**

Mutu laboratorium perguruan tinggi dijamin melalui Sistem Penjaminan Mutu Internal (SPMI), yang wajib dikembangkan setiap perguruan tinggi dan dijalankan dalam siklus penetapan, pelaksanaan, evaluasi, pengendalian, dan peningkatan standar (Kementerian Pendidikan Tinggi, Sains, dan Teknologi, 2025). Mulai tahun 2026, laboratorium di lingkungan Universitas Pembangunan Nasional "Veteran" Jakarta (UPNVJ) dinilai melalui monitoring dan evaluasi (monev) menggunakan Instrumen Monev Laboratorium UPNVJ 2026 v1.1 yang memuat 21 indikator (Universitas Pembangunan Nasional "Veteran" Jakarta, 2026). Instrumen ini antara lain mengacu pada SNI ISO/IEC 17025:2017 tentang persyaratan umum kompetensi laboratorium (Badan Standardisasi Nasional [BSN], 2018; Wijaya et al., 2022). Selain kompetensi teknis, standar tersebut mengatur persyaratan manajemen, seperti struktur organisasi, pengendalian dokumen, dan rekaman yang dapat ditelusuri (BSN, 2018). Instrumen menilai aspek pengelolaan, pengembangan, persiapan, proses, dan evaluasi praktikum dengan skor 1 sampai 4 per indikator. Indikator yang buktinya tidak dapat diverifikasi diberi skor 1, walaupun kegiatannya telah dilakukan.

Laboratorium Fakultas Ilmu Komputer (LabFIK) UPN "Veteran" Jakarta, yang terdiri atas delapan laboratorium bidang (Lampiran 1), akan menjalani monev tersebut. Namun, pengelolaannya belum disiapkan untuk menghasilkan bukti. Keputusan, dokumen, dan rekaman kegiatan laboratorium tidak dikelola di satu tempat. Berdasarkan studi dokumen, informasi praktikum tersimpan pada media yang terpisah (subbab 2.1.2): jadwal kelas disusun fakultas, alokasi asisten dan laporan pelaksanaan dicatat di laboratorium, nilai tersimpan di LeADS dan sistem akademik, dan presensi rinci di SIMPEL. Berdasarkan wawancara tertulis dengan Kepala Laboratorium (KaLab), konsistensi pencatatan, kompetensi dan penugasan personel, serta tindak lanjut keluhan berpotensi sulit dibuktikan selama buktinya masih tersebar. Akibatnya, bukti harus dikumpulkan dan dihitung secara manual menjelang monev, sulit ditelusuri kembali ke kegiatan asalnya, dan kondisinya tidak dapat dipantau sepanjang periode penilaian. Kondisi serupa dilaporkan di perguruan tinggi lain: sistem yang dibangun terpisah per unit menghasilkan data yang ganda dan tidak sinkron (Khair et al., 2022).

Permasalahan tersebut dijawab melalui proyek bersama LabFIK Compliance, yaitu sistem berbasis Odoo 17 Community yang dikembangkan oleh beberapa penelitian. Proyek ini mencakup 21 indikator instrumen monev yang dikelompokkan ke dalam modul fungsional: tata kelola dan dokumen, sumber daya manusia dan kompetensi, pelaksanaan praktikum, aset, serta keselamatan. Seluruh modul memakai data bersama, seperti personel, periode, ruang laboratorium, dan sesi praktikum, sehingga satu fakta cukup dicatat sekali dan dapat menjadi bukti bagi lebih dari satu indikator. Odoo dipilih karena bersifat *open source* dan dapat dikustomisasi (Nurrohmah & Wiratama, 2022). *Addon* bawaannya yang berlisensi LGPL-3, seperti hr dan survey, dapat diperluas tanpa membuat model dari awal. Penerapannya di LabFIK juga telah dicontohkan oleh Anandar (2026) pada perencanaan asisten praktikum, yang dijadikan rujukan dalam proyek ini. Penelitian ini menangani modul pelaksanaan praktikum.

Praktikum adalah bentuk pembelajaran yang paling bergantung pada laboratorium, karena keterampilan mahasiswa dibangun melalui sesi terjadwal yang membutuhkan ruang, perangkat, modul, dan petugas yang siap pada waktu yang sama. Modul pelaksanaan praktikum mencakup enam indikator yang dalam penelitian ini diberi kode PKG-15 sampai PKG-20, yaitu jadwal dan modul tersedia sebelum kegiatan (PKG-15, Persiapan 15), peralatan, perangkat lunak, dan utilitas siap sebelum sesi (PKG-16, Persiapan 16), bahan sesuai bagi praktikum yang memakai bahan fisik (PKG-17, Persiapan 17), sesi terlaksana sesuai jadwal, modul, dan durasi (PKG-18, Proses 18), kompetensi praktikan dinilai secara individual dengan rubrik (PKG-19, Evaluasi 19), serta kepuasan pengguna diukur dan ditindaklanjuti (PKG-20, Evaluasi 20). PKG-15 sampai PKG-19 dinilai dari persentase unit yang memenuhi seluruh kriteria, yaitu sesi untuk PKG-15 sampai PKG-18 dan praktikan untuk PKG-19: skor 4 bila seluruh unit memenuhi, skor 3 untuk 90% sampai kurang dari 100%, skor 2 untuk 70% sampai kurang dari 90%, dan skor 1 di bawahnya. PKG-20 memakai empat kriteria berurutan, dari penetapan survei sampai pembandingan efektivitas perbaikan. Akibatnya, setiap sesi dan praktikan harus memiliki buktinya sendiri dan bukti persiapan harus bertanggal sebelum sesi, sejalan dengan klausul 6.4.4, 7.5.1, dan 8.6.2 SNI ISO/IEC 17025:2017 tentang verifikasi peralatan, rekaman teknis, dan umpan balik pelanggan (BSN, 2018).

Studi dokumen menunjukkan bahwa rekaman praktikum di LabFIK belum dapat dihitung per sesi. Prosedur Operasional Baku (POB) Manajemen Praktikum dan Asistensi belum disahkan, dan lembar alokasi asisten tidak mencantumkan hari, jam, ruang, maupun jumlah mahasiswa pada seluruh 222 baris kelas selama tiga periode, sehingga jadwal yang disahkan, bebas bentrok, dan sesuai kapasitas belum dapat dibuktikan. POB juga belum mengatur pemakaian laboratorium di luar praktikum dan penyelesaian bentrok. Selain itu, KaLab menyebut data jadwal yang datang dari beberapa pihak, gangguan teknis perangkat dan jaringan, serta bukti yang tidak terkumpul dalam satu repositori sebagai kendala yang mungkin muncul. Masalah serupa dilaporkan di laboratorium lain: penjadwalan tanpa rujukan bersama baru menemukan bentrok pada rapat persiapan (Warsono & Mulyono, 2022), kegiatan praktikum sering tumpang tindih dan berjalan di luar perencanaan (Iswanto & Mulyono, 2021), dan administrasi laboratorium yang manual mengurangi akurasi data dan efisiensi waktu (Damanik et al., 2026).

Pelaksanaan sesi dilaporkan asisten melalui Google Form untuk keperluan honor, dengan 1.147 laporan selama empat periode. Akibatnya, pada dua periode yang sudah selesai hanya 75% dan 64% pertemuan berasisten yang terlaporkan, kelas tanpa asisten (42–56% kelas per periode) tidak terekam, dan laporan yang ada memuat laporan ganda, durasi tidak valid, serta pengisian terlambat. Modul tidak berversi dan diunggah ulang pada setiap laporan, kesiapan sarana dicatat sesudah sesi tanpa keputusan tunda, dan jejak pemakaian bahan hampir tidak ada. Nilai praktikan di LeADS dan presensi rinci di SIMPEL tidak disertai rubrik dan tidak tertaut ke kelas di laboratorium. Kuesioner kepuasan sudah dilampirkan pada POB dan situs FIK menyediakan formulir Survei Layanan Laboratorium, tetapi data respons dan tindak lanjutnya tidak ditemukan di laboratorium. Padahal, survei kepuasan diperlukan untuk mengetahui atribut layanan yang belum memuaskan (Cahyaningrum et al., 2024). Skor aspek persiapan, proses, dan evaluasi pun berisiko rendah bukan karena kegiatannya tidak dilakukan, melainkan karena buktinya tidak tersedia per sesi dan per praktikan. KaLab mengarahkan agar catatan sesi diperiksa dosen pengampu dan dikembalikan, bukan dihapus, bila tidak sesuai; modul diberi versi dan pihak yang menyetujui; serta nilai individu tidak disalin ke sistem laboratorium.

Sejumlah penelitian telah memanfaatkan sistem informasi untuk praktikum. Aji et al. (2024) membangun aplikasi penjadwalan praktikum berbasis Android untuk menyampaikan jadwal dan mencegah bentrok antarmata kuliah, dosen, dan rombongan belajar. Warsono dan Mulyono (2022) merancang prototipe penjadwalan yang menjadi rujukan jadwal lintas program studi secara langsung. Hidayati et al. (2025) mengembangkan M-Room berbasis Google Spreadsheet untuk pemesanan ruang laboratorium, pengecekan ketersediaan, dan rekap pemakaian bulanan. Damanik et al. (2026) mengembangkan sistem pemakaian laboratorium komputer yang mencakup jadwal, peminjaman, dan pelaporan kerusakan perangkat, sedangkan Aditia et al. (2023) mengganti kartu kendali kertas dengan presensi praktikum berbasis kode QR. Wijaya et al. (2022) memakai SNI ISO/IEC 17025:2017 sebagai sumber kebutuhan sistem informasi manajemen laboratorium. Penelitian-penelitian tersebut menangani penjadwalan, perangkat, kehadiran, atau standar laboratorium secara terpisah dan belum menghasilkan bukti mutu dari pelaksanaan praktikum. Belum ditemukan penelitian yang merangkai persiapan, pelaksanaan, dan evaluasi praktikum pada satuan sesi yang sama, lalu menghitung pemenuhan indikator monev dari rekaman tersebut.

Kontribusi penelitian ini adalah rancangan keterlacakan dari kriteria instrumen monev ke rekaman bukti pelaksanaan praktikum. Kriteria PKG-15 sampai PKG-20 yang dapat dibuktikan dari data diturunkan menjadi kebutuhan fungsional, aturan bisnis, dan rekaman per sesi, per kelas, atau per survei yang diperiksa sistem, sehingga status setiap indikator dapat ditelusuri kembali ke rekaman asalnya, sedangkan keabsahan isi rekaman tetap dinilai penilai. Pola penurunan ini dapat dijadikan contoh untuk indikator instrumen mutu lain.

Penelitian ini mengembangkan modul Pelaksanaan Praktikum yang memegang PKG-15 sampai PKG-20 dan membangkitkan sesi bertanggal yang juga dirujuk modul lain. Modul merekam persiapan (jadwal yang disahkan, pemakaian laboratorium, versi modul, dan kesiapan sarana per sesi), pelaksanaan (jurnal sesi yang diverifikasi dosen kelas dan perubahan sesi yang disetujui), serta evaluasi (tautan bukti penilaian LeADS per kelas tanpa nilai individu, dan survei kepuasan beserta tindak lanjutnya). Persentase PKG-15 sampai PKG-18 dihitung dari rekaman tersebut, PKG-19 ditunjukkan sebagai persentase kelas yang bukti penilaiannya tertaut, dan PKG-20 ditunjukkan sebagai kriteria tertinggi yang datanya lengkap. Skor akhir tetap ditetapkan penilai, sehingga modul berfungsi sebagai sarana pencatatan, pembuktian, dan pemantauan yang tidak menjamin naiknya skor.

## **1.2.	Identifikasi Masalah**

Berdasarkan latar belakang tersebut, masalah pada persiapan, pelaksanaan, dan evaluasi praktikum di LabFIK diidentifikasi sebagai berikut:

1. Laboratorium tidak memegang jadwal sesi praktikum bertanggal yang disahkan, bentrok ruang dan kesesuaian kapasitas tidak diperiksa, dan pemakaian laboratorium di luar praktikum tidak tercatat, sehingga kriteria jadwal PKG-15 tidak dapat dibuktikan.  
2. Modul praktikum tidak berversi dan tidak terbukti tersedia sebelum sesi, sehingga kriteria modul berlaku PKG-15 tidak dapat dibuktikan.  
3. Kesiapan alat, perangkat lunak, dan utilitas dicatat asisten sesudah sesi tanpa keputusan tunda, sehingga PKG-16 tidak dapat dihitung per sesi.  
4. Bahan untuk praktikum yang memakai bahan fisik tidak diperiksa sebelum sesi dan penggantiannya tidak tercatat, sehingga PKG-17 tidak dapat dibuktikan pada sesi yang mensyaratkannya.  
5. Pelaksanaan sesi hanya dilaporkan untuk keperluan honor asisten, kelas tanpa asisten tidak terekam, laporan tidak diperiksa sehingga laporan ganda dan durasi tidak valid ikut terhitung, dan perubahan sesi tidak tercatat persetujuannya, sehingga PKG-18 tidak dapat dihitung terhadap seluruh sesi yang direncanakan.  
6. Bukti penilaian individual berada di LeADS tanpa tautan ke kelas di laboratorium dan rubriknya belum ada, sehingga PKG-19 tidak dapat ditelusuri.  
7. Data respons survei kepuasan tidak ditemukan di laboratorium, kuesionernya belum mencakup seluruh aspek yang diminta instrumen, dan hasilnya belum ditindaklanjuti dalam satu rangkaian, sehingga kriteria berurutan PKG-20 tidak dapat dibuktikan.  
8. Pemenuhan keenam indikator dicocokkan manual dari beberapa media dan tidak tertelusur ke sesi, kelas, atau survei asalnya, sehingga tidak dapat dipantau sepanjang periode penilaian.

## **1.3.	Batasan Masalah**

Batasan masalah penelitian ini adalah sebagai berikut:

1. Penelitian ini merupakan bagian dari proyek LabFIK Compliance dan hanya mencakup modul Pelaksanaan Praktikum, yaitu PKG-15 sampai PKG-20 Instrumen Monev Laboratorium UPNVJ 2026 v1.1 pada praktikum di Laboratorium FIK UPN "Veteran" Jakarta. Modul untuk indikator lainnya dikembangkan oleh penelitian lain, sedangkan *addon* inti labfik\_core dibangun bersama. PKG-16 dan PKG-17 hanya diterapkan pada sesi luring, dan PKG-17 hanya pada sesi yang modulnya mencantumkan bahan.  
2. Modul dikembangkan sebagai kustomisasi Odoo 17 Community tanpa OpenEduCat dan tanpa *addon* Enterprise.  
3. Data bersama (personel, jabatan, periode, ruang, mata kuliah, kelas, sesi, alat, dan bahan) berada di *addon* inti; penelitian ini hanya mengisi mata kuliah, kelas, dan sesi, memakai alur pengesahan modul Tata Kelola, dan membaca penugasan dari modul SDM.  
4. Data alat hanya dibaca sebagai peringatan pada pemeriksaan kesiapan; kalibrasi, stok, inventaris, dan pemeliharaan alat maupun bahan tidak dikelola modul ini.  
5. Jadwal fakultas masuk melalui impor berkas, sedangkan penilaian (LeADS) dan presensi rinci (SIMPEL) hanya ditautkan. Modul cukup menyimpan tautan bukti penilaian, rubrik, rekap kelengkapan penilaian per kelas, dan tautan presensi; nilai individu, NIM, dan nama praktikan tidak disalin, dan tidak ada integrasi langsung dengan SIAKAD, LeADS, maupun SIMPEL.  
6. Rancangan dibatasi pada fitur yang dibutuhkan untuk membuktikan kriteria instrumen. Penjadwalan otomatis, kalender libur, pengingat, pemeriksaan per unit komputer, register insiden, survei pelaksanaan asisten, penyelarasan survei dengan EDOM, dan rekap honor asisten tidak dirancang; formulir pelaporan asisten untuk honor tetap berjalan di luar sistem.  
7. Sistem menghitung persentase PKG-15 sampai PKG-18 dan persentase kelas berbukti PKG-19 serta menunjukkan kriteria tertinggi PKG-20 yang lengkap; skor akhir ditetapkan penilai. Persentase praktikan yang dinilai lengkap bersifat indikatif karena berasal dari rekap per kelas, begitu pula tingkat respons survei karena pengisian tanpa akun tidak dapat mencegah pengisian berulang. Data uji bersifat fiktif, sedangkan data nyata hanya dikutip sebagai angka agregat tanpa identitas pribadi.

## **1.4.	Tujuan dan Manfaat**

Penelitian ini bertujuan mengembangkan modul Odoo Pelaksanaan Praktikum yang:

1. Mencatat persiapan praktikum, yaitu jadwal sesi bertanggal yang disahkan dan bebas bentrok, versi modul yang berlaku sebelum sesi, serta pemeriksaan kesiapan alat, perangkat lunak, utilitas, dan bahan per sesi (masalah 1 sampai 4).  
2. Merekam pelaksanaan setiap sesi melalui jurnal yang diisi petugas yang hadir dan diverifikasi dosen kelas, serta perubahan sesi yang disetujui, sehingga keterlaksanaan seluruh sesi terencana dapat dihitung (masalah 5).  
3. Menautkan bukti penilaian individual per kelas serta mengelola survei kepuasan beserta evaluasi dan tindak lanjutnya (masalah 6 dan 7).  
4. Menampilkan status pemenuhan PKG-15 sampai PKG-20 yang tertelusur ke rekaman asalnya dan teruji kesesuaiannya dengan hitungan manual (masalah 8).

Manfaat penelitian ini adalah sebagai berikut:

1. Bagi LabFIK, jadwal, kesiapan, pelaksanaan, penilaian, dan kepuasan pengguna tercatat pada sesi dan periode yang sama, sehingga bentrok dan ketidaksiapan diketahui sebelum sesi dimulai dan bukti monev terhimpun tanpa pencocokan manual.  
2. Bagi laboran, asisten, dan dosen, pemeriksaan kesiapan, penerbitan modul, pengisian dan verifikasi jurnal, serta penautan penilaian dikerjakan melalui alur yang sama untuk setiap sesi, terpisah dari pelaporan honor.  
3. Bagi proyek LabFIK Compliance, sesi bertanggal yang dibangkitkan modul ini menjadi rujukan indikator lain, misalnya penugasan petugas pada modul SDM.  
4. Bagi pengembangan keilmuan, penelitian ini memberi contoh rancangan keterlacakan dari kriteria instrumen mutu ke kebutuhan, aturan bisnis, dan rekaman bukti per sesi pada kustomisasi Odoo dengan *Unified Modeling Language* (UML) dan pewarisan, yang dapat dikembangkan untuk fitur yang dibatasi di sini, seperti integrasi langsung dengan sistem akademik universitas.

## **1.5.	Jadwal Kegiatan**

Penelitian ini memakai metode pengembangan *Water-Scrum-Fall* yang diuraikan pada subbab 2.2.4. Tahap analisis dan perancangan dilaksanakan sebelum *sprint* dan menghasilkan rancangan pada Bab II, sedangkan pengembangan dibagi menjadi empat *sprint* berdurasi satu bulan. Setiap *sprint* memuat penyesuaian desain berdasarkan hasil *sprint review* sebelumnya, sehingga rancangan utama tidak disusun ulang. Penyusunan laporan dimulai sejak *sprint* ketiga dan diselesaikan setelah pengujian akhir. Jadwal kegiatan ditunjukkan pada Tabel 1.1; kegiatan yang belum berjalan masih berupa rencana.

Tabel 1.1 Jadwal Kegiatan Penelitian

| No | Kegiatan | Nov 2026 |  |  |  | Des 2026 |  |  |  | Jan 2027 |  |  |  | Feb 2027 |  |  |  | Mar 2027 |  |  |  | Apr 2027 |  |  |  | Mei 2027 |  |  |  |
| :---: | ----- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
|  |  | **1** | **2** | **3** | **4** | **1** | **2** | **3** | **4** | **1** | **2** | **3** | **4** | **1** | **2** | **3** | **4** | **1** | **2** | **3** | **4** | **1** | **2** | **3** | **4** | **1** | **2** | **3** | **4** |
| **Analisis dan Perancangan** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 1 | Identifikasi masalah |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 2 | Pengumpulan data (wawancara dan studi dokumen) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 3 | Analisis kebutuhan sistem |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 4 | Perancangan sistem (UML dan *wireframe*) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 5 | Penyusunan *product backlog* |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Pelaksanaan *Sprint* (*Scrum*)** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 6 | *Sprint planning* |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 7 | Penyesuaian desain |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 8 | Implementasi |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 9 | Pengujian *black box* |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 10 | *Sprint review* |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 11 | *Sprint retrospective* |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Penyelesaian** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 12 | Pengujian akhir (kecocokan status monev dan penerimaan pengguna) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 13 | Penyusunan laporan |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

Keterangan: ■ *Sprint 1*   ■ *Sprint 2*   ■ *Sprint 3*   ■ *Sprint 4*   ■ Di luar *sprint*

# **BAB 2\. RANCANGAN PROYEK**

## **2.1.	Observasi Kondisi Berjalan (AS-IS)**

Observasi menggambarkan pengelolaan praktikum LabFIK yang berjalan saat ini (*as-is*) dan membandingkannya dengan kriteria Instrumen Monev. Observasi dilakukan melalui studi dokumen dan data, wawancara terstruktur secara tertulis dengan KaLab, serta telaah Instrumen Monev dan SNI ISO/IEC 17025:2017. Hasilnya menjadi dasar masalah pada subbab 1.2 dan usulan solusi pada subbab 2.2.

### **2.1.1.	Metode Observasi**

Studi dokumen dan data dilakukan terhadap enam sumber yang berkaitan dengan pengelolaan praktikum LabFIK, seperti pada Tabel 2.1. Setiap sumber dibedakan menjadi dokumen atau data nyata dan draf. Dokumen berstatus draf hanya dipakai sebagai pembanding format, bukan sebagai bukti kondisi laboratorium. D2 dan D3 memuat data pribadi asisten dan dosen, sehingga yang diambil hanya struktur kolom dan angka agregat.

Tabel 2.1 Dokumen yang Dikaji

| Kode | Dokumen | Sifat dan Periode | Indikator |
| :---- | :---- | :---- | :---- |
| D1 | Prosedur Operasional Baku (POB) Manajemen Praktikum dan Asistensi FIK, 17 langkah dan 10 lampiran | Dokumen nyata, belum disahkan; 2025 | PKG-15–20 |
| D2 | Lembar Alokasi Pertemuan Asisten Praktikum | Data nyata; 2025/2026 Ganjil sampai 2026/2027 Ganjil (3 periode) | PKG-15, 18 |
| D3 | Google Form Pelaksanaan Asistensi Praktikum beserta lembar responsnya (1.147 laporan) | Data nyata; 2024/2025 Genap sampai 2026/2027 Ganjil (4 periode) | PKG-15–19 |
| D4 | Paket dokumen manajemen praktikum 2026 (23 dokumen) | Draf yang belum divalidasi; 2026 | PKG-15–20 |
| D5 | Paket dokumen monev laboratorium | Draf; 2026 | PKG-15–20 |
| D6 | Lembar wawancara KaLab | Data primer; jawaban tertulis diterima 19 November 2026 | PKG-15–20 |

Dokumen nyata tidak ditemukan untuk jadwal kuliah praktikum bertanggal, daftar perangkat lunak beserta lisensinya, stok bahan, rubrik penilaian, rekap nilai, maupun hasil survei kepuasan.

Wawancara dengan KaLab dilaksanakan sebagai wawancara terstruktur secara tertulis. Daftar pertanyaan, yang terdiri atas 10 pertanyaan umum (U1–U10) dan 19 pertanyaan pelaksanaan praktikum (P1–P19), diserahkan saat pertemuan dengan KaLab pada 5 November 2026, dijawab secara tertulis melalui Google Sheets atas permintaan narasumber, dan diterima pada 19 November 2026. Daftar pertanyaan dan jawaban tersebut dimuat pada Lampiran 1 sebagaimana diterima, tanpa penyuntingan. Sebagian besar jawaban berupa usulan tata kelola, bukan uraian praktik yang sudah berjalan, sehingga kondisi saat ini ditetapkan melalui studi dokumen dan data. Sesuai panduan validasi pada lembar wawancara, jawaban dibedakan menjadi tiga jenis: fakta yang bersumber dari situs resmi FIK, yang diperlakukan sebagai dokumen publik; usulan tata kelola, yang dipakai sebagai arahan rancangan dan tidak dianggap praktik yang sudah berjalan; serta hal yang masih perlu dikonfirmasi kepada pemilik dokumen. Selain itu, wawancara dipakai untuk menggali kendala yang dipandang narasumber berpotensi muncul (P1 dan P18) serta batasan sistem (U10 dan P19). Wawancara dengan laboran belum dilaksanakan. Kriteria PKG-15 sampai PKG-20 beserta klausul SNI ISO/IEC 17025:2017 yang dirujuknya dipakai sebagai patokan untuk menilai kesenjangan.

### **2.1.2.	Kondisi Saat Ini**

Kondisi saat ini diuraikan mengikuti urutan pengelolaan praktikum dalam satu semester, mulai dari penyusunan jadwal sampai evaluasi. Angka pada subbab ini adalah olahan penulis atas D2 dan D3.

Pada sisi prosedur, POB Manajemen Praktikum dan Asistensi (D1) sudah disusun dalam lima kelompok tahap, yaitu perencanaan, pelaksanaan, evaluasi, pengendalian, dan peningkatan, tetapi belum disahkan: nomor dokumen, tanggal efektif, dan lembar pengesahannya masih kosong.

Pada jadwal dan ruang, POB menyebut asisten berkoordinasi dengan dosen berdasarkan tabel jadwal kelas, tetapi tabel tersebut tidak dilampirkan dan dipegang di luar laboratorium. Pada D2, kolom hari, jam mulai, dan jam selesai kosong di seluruh 222 baris kelas selama tiga periode, dan tidak ada kolom ruang maupun jumlah mahasiswa. Laboratorium tidak memegang daftar sesi bertanggal, sehingga jumlah seluruh sesi yang seharusnya terlaksana, termasuk pada kelas tanpa asisten, tidak dapat dihitung dan bentrok ruang tidak dapat diperiksa sebelum semester. POB juga tidak mengatur pemakaian laboratorium di luar praktikum maupun penyelesaian bentrok. Menurut KaLab, situs resmi FIK menyediakan formulir daring peminjaman ruang laboratorium, tetapi rekaman keputusan dan pemeriksaan bentroknya tidak ditemukan.

Pada modul praktikum, templat modul pada lampiran POB memiliki kolom penyusun, pereviu, dan pengesah, tetapi tanpa nomor versi. Dalam praktik, asisten mengunggah ulang modul pada setiap laporan: dari 1.064 laporan yang memuat modul terdapat 1.062 berkas berbeda, sehingga tidak ada modul acuan yang dapat dibuktikan tersedia sebelum sesi.

Pada kesiapan sarana dan bahan, POB merancang pemantauan kesiapan oleh laboran per kelas dan per ruang, tetapi dalam praktik kesiapan dicatat asisten melalui D3 sesudah sesi. Sebanyak 104 laporan menyatakan "Siap" sekaligus mencatat kendala, dan 11 sesi berstatus "Belum Siap" tetap dilaksanakan tanpa keputusan tunda. Kendala sarana muncul pada sekitar 14% laporan, terutama komputer (31 laporan), jaringan (27), perangkat lunak (22), proyektor dan audio (16), serta jumlah komputer yang kurang (8). Jejak bahan habis pakai hanya ada pada tiga laporan, yaitu praktik *crimping* kabel jaringan, sejalan dengan keterangan KaLab bahwa kegiatan tertentu dapat memakai bahan fisik, seperti sensor, mikrokontroler, dan filamen, yang jenisnya masih perlu dipastikan per mata kuliah.

Pada pelaksanaan sesi, D3 hanya diisi asisten dan direkap per asisten untuk keperluan honor, bukan sebagai bukti mutu. Akibatnya, kelas tanpa asisten, yaitu 56%, 42%, dan 56% dari seluruh kelas pada tiga periode, tidak memiliki rekaman, dan pada kelas berasisten pun laporan hanya mencakup 258 dari 344 pertemuan (75%) pada 2025/2026 Ganjil dan 415 dari 644 pertemuan (64%) pada 2025/2026 Genap. Terdapat 62 laporan ganda, 148 laporan (13%) dengan durasi tidak valid, median keterlambatan pelaporan hingga 29,5 hari pada periode terburuk, 55 sesi daring tanpa persetujuan tercatat, dan 70 laporan dengan asisten yang berbeda dari rencana. Presensi laboran tidak dicatat, presensi praktikan hanya berupa jumlah, penyesuaian jadwal diserahkan kepada asisten tanpa formulir, dan laporan tidak diperiksa sebelum direkap.

Pada penilaian, formulir laporan dan lembar asistensi tidak memiliki kolom nilai, rubrik, atau umpan balik, dan templat modul hanya mencantumkan bobot nilai, sehingga laboratorium tidak memegang bukti penilaian individual. Menurut KaLab, nilai resmi tetap dicatat pada sistem akademik atau LMS yang ditetapkan universitas (P14), yang di UPNVJ berupa LeADS.

Pada kepuasan pengguna, kuesioner peserta pada lampiran POB berisi 15 butir skala 1–5 dan satu butir saran, meminta nama praktikan, tidak memuat butir keselamatan dan akses, serta tidak menetapkan populasi dan target responden. Menurut KaLab, situs FIK juga menyediakan formulir Survei Layanan Laboratorium dan survei pelaksanaan asisten, tetapi data respons dan tindak lanjutnya tidak ditemukan. POB sudah memiliki lembar evaluasi kendala dengan pola penyebab, solusi, penanggung jawab, dan tenggat yang dapat dijadikan dasar rencana tindak lanjut.

Dari sisi alur informasi, struktur D1 sampai D3 menunjukkan bahwa informasi praktikum mengalir melalui media yang terpisah: jadwal kelas dari fakultas, alokasi asisten di D2, laporan sesi di D3 yang direkap untuk honor, modul sebagai lampiran laporan, nilai di LeADS, dan presensi rinci di SIMPEL. Tidak ada data yang menghubungkan rencana sesi, kesiapan, pelaksanaan, dan penilaian, sehingga satu indikator monev harus dijawab dengan mencocokkan beberapa media secara manual. KaLab juga menyebut kendala yang mungkin muncul dan sejalan dengan temuan tersebut, yaitu data jadwal dari banyak pihak, pencatatan yang tersebar, dan bukti yang tidak berada dalam satu repositori (P18); daftar kendala yang benar-benar terjadi masih perlu divalidasi.

KaLab juga memberikan arahan tata kelola yang dipakai pada subbab 2.3. Karena berupa usulan, arahan ini tidak dimasukkan ke kondisi saat ini: (1) laboratorium memetakan kelas ke ruang berdasarkan kapasitas dan spesifikasi, dan pejabat pengesah jadwal perlu ditetapkan, sedangkan pemakaian di luar praktikum diajukan dengan mencantumkan pemohon, tujuan, waktu, jumlah peserta, ruang, dan kebutuhan fasilitas; (2) modul disusun dosen pengampu atau koordinator mata kuliah, diberi versi, tanggal, dan pihak yang menyetujui, dan perubahan mendadak wajib disertai catatan revisi; (3) kesiapan diperiksa dengan daftar periksa singkat sebelum setiap sesi, dan status siap atau tunda ditetapkan KaLab atau petugas yang diberi kewenangan; (4) catatan sesi diisi asisten atau dosen yang hadir, diperiksa dosen pengampu, dan laporan ganda atau tidak sesuai dikembalikan untuk diperbaiki, bukan dihapus; (5) nilai resmi tetap di sistem akademik, sedangkan laboratorium cukup menyimpan rubrik, tautan, dan rekap kelengkapan penilaian per kelas; (6) survei dilaksanakan di akhir semester untuk mahasiswa, dosen, asisten, dan pengguna ruang, lalu ditindaklanjuti dengan penanggung jawab dan tenggat; serta (7) hak akses berbasis peran, dengan admin mengelola formulir dan arsip.

### **2.1.3.	Kesenjangan terhadap Instrumen**

Perbandingan kriteria setiap indikator dengan kondisi saat ini ditunjukkan pada Tabel 2.2.

Tabel 2.2 Kesenjangan Kondisi Saat Ini terhadap Instrumen Monev

| Indikator | Kriteria Instrumen | Kondisi Saat Ini (Sumber) | Kesenjangan |
| :---- | :---- | :---- | :---- |
| PKG-15 | C1 jadwal sah dan dipublikasikan sebelum sesi; C2 tanpa bentrok ruang; C3 sesuai kapasitas ruang; C4 modul berlaku tersedia sebelum sesi | Hari dan jam kosong di 222 baris kelas, tanpa ruang dan jumlah mahasiswa; bentrok dan pemakaian lab lain tidak diatur POB; keputusan peminjaman ruang tidak terekam; modul tanpa versi (D1, D2, D3, D6) | Belum ada jadwal sesi yang disahkan, pemeriksaan bentrok dan kapasitas, serta modul berversi |
| PKG-16 | S1 diperiksa sebelum sesi; S2 semua butir wajib siap; S3 perangkat lunak sesuai modul dan berlisensi; S4 keputusan siap atau tunda tercatat | Dicatat asisten sesudah sesi; 104 laporan "Siap" dengan kendala; 11 sesi "Belum Siap" tetap berjalan (D3) | Belum ada pemeriksaan oleh laboran sebelum sesi dengan keputusan yang tercatat |
| PKG-17 | B1 bahan diperiksa sebelum sesi; B2 jumlah, mutu, dan label sesuai; B3 penggantian bahan disetujui | Jejak bahan hanya pada 3 laporan (D3) | Belum ada daftar bahan per modul dan pemeriksaannya |
| PKG-18 | C1 terlaksana; C2 sesuai jadwal atau perubahan disetujui; C3 durasi memenuhi; C4 sesuai modul; C5 presensi lengkap dan *log book* | Pencatatan untuk honor dan tidak diperiksa; 42–56% kelas tanpa rekaman; cakupan laporan 64–75%; laporan ganda, durasi tidak valid, dan terlambat; perubahan sesi tanpa persetujuan (D2, D3) | Belum ada satu jurnal per sesi untuk semua kelas yang diperiksa penanggung jawab kelas, dan belum ada perubahan sesi yang disetujui |
| PKG-19 | P1 bukti unjuk kerja individual; P2 rubrik; P3 umpan balik; P4 remediasi | Penilaian di LeADS; laboratorium tidak memegang bukti; rubrik belum ada (D1, D3) | Belum ada tautan bukti penilaian per kelas dan rubrik pada modul |
| PKG-20 | K1 survei ditetapkan; K2 mencakup enam aspek dan target respons; K3 dilaksanakan dan dianalisis; K4 ditindaklanjuti dan dibandingkan antarperiode | Kuesioner POB dan formulir survei situs FIK ada, tetapi data respons dan tindak lanjut tidak ditemukan; kuesioner POB belum mencakup keselamatan dan akses (D1, D6) | Belum ada survei per periode yang ditetapkan, dianalisis, dan ditindaklanjuti |

Kesenjangan tersebut menunjukkan bahwa masalah utamanya bukan ketiadaan kegiatan, melainkan ketiadaan rekaman yang dibuat saat kegiatan berlangsung oleh orang yang bertanggung jawab.

### **2.1.4.	Pihak yang Terlibat**

Pihak yang terlibat dalam pengelolaan praktikum menurut POB dan data yang dikaji, beserta kebutuhannya terhadap sistem, ditunjukkan pada Tabel 2.3. Dari peran tersebut diturunkan aktor sistem (subbab 2.3.2.1).

Tabel 2.3 Pihak yang Terlibat dalam Pengelolaan Praktikum

| Pihak | Peran Saat Ini | Kebutuhan terhadap Sistem |
| :---- | :---- | :---- |
| Kepala Laboratorium | Mengelola praktikum, meninjau alokasi, serta mengevaluasi kendala dan kuesioner | Memutuskan pengajuan, mengelola survei, dan memantau status keenam indikator |
| Laboran dan teknisi | Menyiapkan sarana serta memantau alokasi dan kesiapan secara manual | Mengimpor jadwal, mencatat pemakaian laboratorium, dan memeriksa kesiapan; aksesnya dapat diberikan kepada admin laboratorium |
| Asisten praktikum | Membantu sesi dan melaporkannya melalui Google Form untuk honor | Mengisi jurnal sesi dan membaca modul berlaku; formulir honor tetap di luar sistem |
| Dosen | Memberi materi, memperbarui modul, dan menilai di LeADS | Menerbitkan modul, memverifikasi jurnal kelasnya, dan menautkan bukti penilaian |
| Praktikan dan pengguna ruang | Mengikuti praktikum atau memakai ruang | Mengisi survei tanpa akun; peminjaman dicatat laboran |
| Fakultas, pimpinan, dan sistem lain | Tim jadwal menyusun jadwal kelas, pimpinan mengesahkan POB, tata usaha mengurus honor, serta LeADS dan SIMPEL menyimpan nilai dan presensi | Di luar sistem; jadwal diimpor, sedangkan LeADS dan SIMPEL ditautkan |

Temuan pada subbab 2.1 dirumuskan menjadi masalah M1 sampai M8 pada Tabel 2.4, yang sama dengan butir 1 sampai 8 pada subbab 1.2.

## **2.2.	Usulan Solusi**

Subbab ini menjelaskan sistem yang diusulkan untuk menjawab masalah pada subbab 2.1, meliputi gambaran solusi, fitur utama, kebutuhan sistem, metode, dan platform.

### **2.2.1.	Gambaran Solusi**

Solusi yang diusulkan adalah modul Pelaksanaan Praktikum di atas Odoo 17 Community sebagai bagian dari sistem LabFIK Compliance. Gagasan utamanya adalah menjadikan sesi bertanggal sebagai tulang punggung pencatatan: jadwal membangkitkan sesi, laboran memeriksa kesiapannya sebelum jam mulai, petugas yang hadir mengirim jurnalnya, dan dosen kelas memverifikasinya. Versi modul berfungsi sebagai daftar kebutuhan, karena perangkat lunak, bahan, dan rubrik yang tercantum di dalamnya menjadi acuan pemeriksaan kesiapan dan penilaian. Setiap rekaman dibuat saat kegiatan terjadi oleh orang yang bertugas, sehingga status indikator dapat dihitung dari rekaman tersebut tanpa diisi manual.

Modul ini diwujudkan sebagai *addon* labfik\_praktikum dalam susunan *addon* proyek LabFIK Compliance. Setiap anggota kelompok memegang satu modul fungsional yang diwujudkan sebagai satu *addon*, yaitu paket modul Odoo yang dapat dipasang secara terpisah, sedangkan data yang dipakai lebih dari satu modul ditempatkan di *addon* inti labfik\_core. Susunan *addon* yang berkaitan dengan modul ini ditunjukkan pada Gambar 2.1.

[gambar]

Gambar 2.1 Diagram *Package* *Addon* Modul Pelaksanaan Praktikum

Berdasarkan Gambar 2.1, labfik\_core bergantung pada *addon* bawaan hr dan mail. *Addon* ini berisi data bersama, yaitu periode, ruang, personel, jabatan, alat, dan bahan, serta *mixin* bersama yang dirancang dalam modul Tata Kelola, di antaranya *mixin* pengesahan, rekaman bukti, dan kriteria. Mata Kuliah, Kelas, dan Sesi diusulkan penulis ke *addon* ini: modul Praktikum mengisi mata kuliah dan kelas, membangkitkan sesi, mengubah statusnya, dan memperluasnya dengan *field* hitung, sedangkan data inti lainnya hanya dibaca. *Addon* labfik\_praktikum memuat Penetapan Jadwal, Pengajuan, Versi Modul, Pemeriksaan Kesiapan, Jurnal Sesi, Penilaian Kelas, Survei, Evaluasi Survei, dan status monev. *Addon* ini bergantung pada labfik\_core, pada labfik\_sdm untuk membaca penugasan asisten per kelas dan laboran per ruang, serta pada *addon* bawaan survey yang diperluas untuk survei kepuasan. Penetapan Jadwal mewarisi *mixin* pengesahan, sehingga diajukan dan disahkan melalui *use case* pengesahan modul Tata Kelola. Modul ini hanya mengubah data miliknya sendiri.

*Addon* labfik\_core dimiliki bersama oleh seluruh modul proyek LabFIK Compliance. Setiap model di dalamnya dibangun oleh modul yang pertama membutuhkannya: perluasan personel dan jabatan, periode, ruang, serta *mixin* bersama oleh modul Tata Kelola; mata kuliah, kelas, dan sesi oleh modul ini; sedangkan alat dan bahan diusulkan kelompok Aset dan Keselamatan. Model, *field*, dan *method* yang dipakai lintas modul ditetapkan dalam kontrak antarmuka bersama. Modul lain hanya menambah *field* melalui pewarisan pada *addon* masing-masing, seperti *field* hitung sesi yang ditambahkan labfik\_praktikum, dan perubahan isi kontrak harus disetujui seluruh modul pemakainya. Dengan demikian, perubahan dari penelitian lain tidak dapat mengubah data yang dipakai modul ini tanpa persetujuan.

Sesi menjadi titik temu antarmodul: modul ini membangkitkannya, sedangkan modul lain merujuknya tanpa mengubah model Sesi pada labfik\_core (KNF-PRK-09). Modul SDM, misalnya, membaca sesi berstatus Terlaksana sebagai pembagi indikator penugasan petugas. Jadwal fakultas, LeADS, dan SIMPEL tidak diintegrasikan langsung; jadwal masuk melalui impor berkas, sedangkan penilaian dan presensi rinci masuk sebagai tautan (KNF-PRK-10).

### **2.2.2.	Fitur Utama**

Keenam indikator memakai tiga pola pembuktian. PKG-15 sampai PKG-18 dinilai dari persentase sesi yang memenuhi seluruh kriterianya, sehingga setiap sesi harus memiliki jadwal, modul, dan jurnalnya sendiri, ditambah pemeriksaan kesiapan bagi sesi luring. PKG-19 menuntut bukti penilaian setiap praktikan, yang tetap berada di LeADS dan dirujuk per kelas melalui tautan dan rubrik. PKG-20 memakai empat kriteria berurutan, yaitu survei ditetapkan (K1), mencakup enam aspek dan target respons (K2), dilaksanakan dan dianalisis (K3), serta ditindaklanjuti dan dibandingkan antarperiode (K4). Karena itu, fitur dikelompokkan menjadi jadwal dan sesi, versi modul, pemeriksaan kesiapan, jurnal dan perubahan sesi, penilaian kelas, survei kepuasan, serta status monev.

Seluruh fitur memakai sesi bertanggal sebagai rujukan. Impor jadwal membangkitkan sesi, dan penetapan jadwalnya disahkan melalui mekanisme pengesahan modul Tata Kelola. Pemakaian laboratorium dan perubahan sesi memakai satu pola pengajuan yang diputuskan KaLab dan memeriksa bentrok dengan cara yang sama. Pemeriksaan kesiapan, jurnal sesi, dan survei kepuasan berturut-turut sejalan dengan klausul 6.4.4, 7.5.1, dan 8.6.2 SNI ISO/IEC 17025:2017 tentang verifikasi peralatan, rekaman teknis, dan umpan balik pelanggan (BSN, 2018). Status monev menghitung persentase PKG-15 sampai PKG-18 dan persentase kelas berbukti PKG-19 serta menunjukkan kriteria tertinggi PKG-20 yang lengkap secara data, sedangkan skor akhirnya tetap ditetapkan penilai.

Rancangan dibatasi dengan prinsip titik tengah (*sweet spot*): setiap kriteria instrumen harus dapat dibuktikan, tetapi fitur yang tidak dibutuhkan untuk itu dan menambah kerumitan tidak dirancang. Fitur dibagi menjadi lapis Inti, yaitu fitur yang bila tidak ada membuat suatu kriteria tidak terbukti atau alurnya terputus, dan lapis Pelengkap, yang memperkuat rancangan dengan biaya kecil. Keterkaitan masalah, tujuan, dan fitur ditunjukkan pada Tabel 2.4, dengan T1 sampai T4 sebagai butir tujuan pada subbab 1.4. Masalah pada tabel tersebut dirumuskan dari temuan studi dokumen pada subbab 2.1, dengan kendala yang disebutkan narasumber sebagai pendukung, sedangkan fitur yang tidak dirancang tercantum pada batasan masalah subbab 1.3.

Tabel 2.4 Pemetaan Masalah, Tujuan, dan Fitur

| Masalah | Tujuan | Fitur |
| :---- | :---- | :---- |
| M1. Jadwal sesi bertanggal yang disahkan tidak ada; bentrok dan kapasitas tidak diperiksa; pemakaian laboratorium lain tidak tercatat | T1. Mencatat jadwal sesi bertanggal yang disahkan dan bebas bentrok | Inti: impor jadwal dan pembangkitan sesi, pemeriksaan bentrok dan kapasitas, penetapan jadwal yang disahkan, pengajuan pemakaian laboratorium, serta jadwal terpadu dan rekaman konflik. Pelengkap: impor mata kuliah dan kelas, penarikan pengajuan, notifikasi (KF-PRK-01–11, 45, 47, 49\) |
| M2. Modul tidak berversi dan tidak terbukti tersedia sebelum sesi | T1. Mencatat versi modul yang berlaku sebelum sesi | Inti: versi modul berisi berkas, rubrik, perangkat lunak, dan bahan yang diterbitkan dosen koordinator mata kuliah, dengan satu versi berlaku (KF-PRK-12–14) |
| M3. Kesiapan dicatat asisten sesudah sesi tanpa keputusan tunda | T1. Mencatat pemeriksaan kesiapan alat, perangkat lunak, dan utilitas per sesi | Inti: pemeriksaan kesiapan per sesi luring oleh laboran dengan butir dari modul dan keputusan siap atau tunda. Pelengkap: rekap kesiapan per ruang, peringatan dari data alat bersama (KF-PRK-15–18, 21, 52\) |
| M4. Bahan tidak diperiksa dan penggantiannya tidak tercatat | T1. Mencatat pemeriksaan bahan per sesi | Inti: butir bahan dari daftar bahan modul per pertemuan dan persetujuan substitusi oleh dosen kelas (KF-PRK-16, 19, 20\) |
| M5. Pelaksanaan dicatat untuk honor; kelas tanpa asisten tidak terekam; laporan tidak diperiksa; perubahan sesi tanpa persetujuan | T2. Merekam pelaksanaan setiap sesi melalui jurnal yang diverifikasi dan perubahan sesi yang disetujui | Inti: satu jurnal per sesi untuk semua kelas, verifikasi dan pengembalian jurnal oleh dosen kelas, perubahan sesi yang diputuskan KaLab. Pelengkap: rekap keterlaksanaan, penanda jurnal terlambat, penanda petugas (KF-PRK-22–30, 46, 51, 53, 54\) |
| M6. Bukti penilaian individual dan rubrik tidak ada di laboratorium | T3. Menautkan bukti penilaian individual per kelas | Inti: tautan bukti penilaian LeADS per kelas dan rubrik pada versi modul. Pelengkap: rekap kelengkapan penilaian per kelas, daftar kelas yang belum lengkap (KF-PRK-12, 31, 32, 55\) |
| M7. Survei tanpa data respons, belum mencakup seluruh aspek, dan tidak ditindaklanjuti | T3. Mengelola survei kepuasan beserta evaluasi dan tindak lanjutnya | Inti: survei per periode dengan enam aspek, populasi, dan target respons; respons anonim; evaluasi, rencana tindak lanjut, dan penilaian efektivitas. Pelengkap: pembatalan penetapan survei (KF-PRK-33–38, 48\) |
| M8. Status indikator dicocokkan manual dari beberapa media dan tidak tertelusur | T4. Menampilkan status pemenuhan keenam indikator yang tertelusur ke rekaman asalnya | Inti: status monev yang dihitung dari rekaman dan laporan bukti untuk penilai (KF-PRK-39–44) |

### **2.2.3.	Kebutuhan Sistem**

Kebutuhan fungsional (KF) diturunkan dari kriteria dan bukti dukung instrumen, lalu dibedakan menjadi kebutuhan *evident*, yang dikerjakan pengguna melalui antarmuka, dan kebutuhan *hidden*, yang dikerjakan sistem sebagai akibat fungsi lain (Wazlawick, 2024). Contoh kebutuhan *hidden* adalah penolakan sesi yang bentrok dan perhitungan status monev. Modul ini memiliki 54 kebutuhan fungsional, terdiri atas 43 lapis Inti dan 11 lapis Pelengkap. Tiga kebutuhan, yaitu KF-PRK-53 sampai 55, ditambahkan dari hasil wawancara KaLab, sedangkan kebutuhan impor nilai per praktikan (KF-PRK-50) dihapus tanpa memakai ulang nomornya. Ringkasannya per area ditunjukkan pada Tabel 2.5, sedangkan daftar lengkapnya, beserta jenis dan lapisnya, dimuat pada Lampiran 2\.

Tabel 2.5 Ringkasan Kebutuhan Fungsional

| Area | Kebutuhan Fungsional (KF-PRK) |
| :---- | :---- |
| Jadwal dan sesi (PKG-15) | Mengelola mata kuliah dan kelas (01) serta mengimpornya (02); mengimpor jadwal kelas dan membangkitkan sesi (03); menolak bentrok ruang (04); memperingatkan kelebihan kapasitas (05); menyusun dan mengesahkan penetapan jadwal (06) serta menerbitkannya sebagai PDF (07); membaca sesi belum terpublikasi saat penetapan dicabut (45); mencatat (08) dan memutuskan (09) pemakaian laboratorium; menarik pengajuan (47); memberi notifikasi (49); menampilkan jadwal terpadu (10) dan rekaman konflik (11) |
| Versi modul (PKG-15) | Menerbitkan versi modul berisi berkas, rubrik, perangkat lunak, dan bahan per pertemuan (12); menjaga satu versi berlaku (13); membuka versi berlaku (14) |
| Kesiapan sarana dan bahan (PKG-16, PKG-17) | Mencatat pemeriksaan kesiapan per sesi luring (15); membuat butir perangkat lunak dan bahan per pertemuan dari versi modul (16); mencatat lisensi (17) dan keputusan siap atau tunda (18); mencatat butir bahan dan substitusinya (19); menyetujui substitusi (20); menampilkan rekap kesiapan per ruang (21); membaca ketersediaan alat sebagai peringatan (52) |
| Pelaksanaan sesi (PKG-18) | Mengisi jurnal sesi (22) beserta presensi petugas (23) dan *log book* (24); mengirim jurnal dengan validasi (25); memverifikasi (53) atau mengembalikan (54) jurnal; memperbarui status sesi (26); mengajukan (27) dan memutuskan (28) perubahan sesi; membaca sesi tidak lagi ditunda saat perubahan ditolak (46); menampilkan rekap keterlaksanaan (29); menandai jurnal terlambat (30) dan petugas di luar penugasan (51) |
| Penilaian individual (PKG-19) | Mencatat tautan bukti penilaian kelas (31); menampilkan daftar kelas yang belum lengkap (32); melampirkan rekap kelengkapan penilaian per kelas (55) |
| Kepuasan pengguna (PKG-20) | Menyusun (33) dan menetapkan (34) survei; mengisi survei tanpa nama (35); mencatat evaluasi dan rencana tindak lanjut (36); menilai efektivitas tindak lanjut (37); menampilkan hasil per aspek dan perbandingan antarperiode (38); membatalkan penetapan survei (48) |
| Status monev dan bukti | Menghitung persentase PKG-15 sampai PKG-18 hingga tanggal acuan (39) dan persentase kelas berbukti PKG-19 (40); menampilkan kriteria tertinggi PKG-20 (41); menerbitkan laporan bukti (42); mengelola pengaturan modul (43); mencatat jejak audit dan menolak penghapusan bukti (44) |

Kebutuhan nonfungsional (KNF) pada Tabel 2.6 dikelompokkan menurut karakteristik mutu ISO/IEC 25010 (International Organization for Standardization, 2011\) dan dibatasi pada syarat yang mengikat modul secara keseluruhan; syarat per data atau per proses menjadi aturan bisnis (subbab 2.3.3).

Tabel 2.6 Kebutuhan Nonfungsional

| Kode | Kebutuhan Nonfungsional | Kategori |
| :---- | :---- | :---- |
| KNF-PRK-01 | Berjalan di Odoo 17 Community tanpa OpenEduCat dan tanpa *addon* Enterprise | Kompatibilitas |
| KNF-PRK-02 | Hak akses diatur per grup pengguna, sehingga dosen dan asisten hanya mengakses data kelasnya dan responden mengisi survei tanpa akun | Keamanan |
| KNF-PRK-03 | Data per praktikan tidak disimpan; presensi berupa jumlah, sedangkan penilaian berupa tautan dan rekap per kelas | Keamanan |
| KNF-PRK-04 | Respons survei anonim | Keamanan |
| KNF-PRK-05 | Identitas sesi tidak diketik ulang oleh pengisi jurnal | Kegunaan |
| KNF-PRK-06 | Masukan divalidasi untuk mencegah jam tidak valid dan laporan ganda | Kegunaan |
| KNF-PRK-07 | Rekaman bukti tidak dapat dihapus dan setiap koreksinya tercatat | Keamanan |
| KNF-PRK-08 | Model memakai pewarisan dari *mixin* bersama dan *addon* bawaan | Pemeliharaan |
| KNF-PRK-09 | Modul lain dapat merujuk sesi tanpa mengubah model Sesi pada labfik\_core; *field* tambahan ditambahkan melalui pewarisan pada *addon* masing-masing | Pemeliharaan |
| KNF-PRK-10 | Tidak terintegrasi langsung dengan SIAKAD, LeADS, dan SIMPEL; data masuk melalui impor berkas dan tautan | Kompatibilitas |
| KNF-PRK-11 | Antarmuka berbahasa Indonesia | Kegunaan |
| KNF-PRK-12 | Ambang durasi minimal, batas hari pengisian jurnal, dan sah tidaknya sesi daring berupa pengaturan yang dapat diubah KaLab tanpa mengubah program | Portabilitas |
| KNF-PRK-13 | Jadwal periode dan laporan bukti dapat diterbitkan sebagai PDF | Kegunaan |
| KNF-PRK-14 | Jurnal sesi dapat diisi dari peramban ponsel | Kegunaan |
| KNF-PRK-15 | Data uji bersifat fiktif; data nyata hanya dikutip sebagai angka agregat | Keamanan |

Kode kriteria pada Tabel 2.7 adalah penomoran penulis atas rumusan instrumen. Setiap kriteria yang diperiksa sistem berpasangan dengan kebutuhan yang mencatat buktinya dan kebutuhan yang memeriksa bukti itu, sedangkan status kalibrasi alat berada di luar modul ini (batasan 4) dan keamanan penggantian bahan dinilai dosen kelas saat menyetujuinya. Seluruh rekaman bukti juga dijaga oleh jejak audit (KF-PRK-44), dan hasilnya diterbitkan sebagai laporan bukti (KF-PRK-42).

Tabel 2.7 Pemetaan Kriteria Instrumen ke Kebutuhan Fungsional

| Indikator | Kebutuhan Pencatatan per Kriteria (KF-PRK) | Kebutuhan Pengecekan (KF-PRK) |
| :---- | :---- | :---- |
| PKG-15 | C1: 03, 06, 07; C2: 08, 09, 10; C3: 01; C4: 12, 14 | 04, 05, 11, 13, 39 |
| PKG-16 | S1 dan S2: 15; S3: 12, 16, 17; S4: 18 | 39 |
| PKG-17 | B1: 12, 16; B2: 19; B3: 19, 20 | 39 |
| PKG-18 | C1: 22, 53, 54; C2: 22, 27, 28; C3 dan C4: 22; C5: 23, 24 | 25, 26, 39, 43 |
| PKG-19 | P1: 31; P2: 12, 31; P3 dan P4: 31 (tautan LeADS), 55 (indikatif) | 32, 40 |
| PKG-20 | K1: 33, 34; K2: 33, 34; K3: 35, 36; K4: 36, 37 | 38, 41 |

### **2.2.4.	Metode Pengembangan dan Perancangan**

Metode pengembangan yang digunakan adalah *Water-Scrum-Fall*, yaitu gabungan yang menyelesaikan analisis dan perancangan di depan seperti *waterfall*, pengembangan iteratif dengan *Scrum* di tengah, serta pengujian dan rilis di akhir (Setyoko et al., 2024). Urutan ini dipilih karena seminar proposal menilai kebutuhan dan rancangan sebelum program dibuat, sedangkan *Scrum*, yang membagi pengembangan menjadi siklus pendek bernama *sprint*, dipakai pada tahap pengembangan karena tiga alasan. Pertama, kriteria instrumen masih dapat ditafsirkan berbeda, sehingga hasil setiap *sprint* perlu segera ditunjukkan kepada KaLab. Kedua, modul ini dikembangkan bersamaan dengan modul anggota lain yang memakai *addon* inti yang sama, sehingga perubahan pada data dan *mixin* bersama perlu diselaraskan secara berkala dengan kelompok. Ketiga, pekerjaan dapat diurutkan menurut ketergantungan antarbagian, sehingga sesi yang dirujuk seluruh area lain dibangun lebih dahulu. Tahapan *Water-Scrum-Fall* yang dipakai ditunjukkan pada Gambar 2.2.

[gambar]

Gambar 2.2 Metode Pengembangan *Water-Scrum-Fall*

Berdasarkan Gambar 2.2, *Water-Scrum-Fall* dijalankan dalam tiga tahap. Pada tahap *Water*, kebutuhan dianalisis dari instrumen, studi dokumen dan data, serta wawancara KaLab, lalu rancangan disusun pada subbab 2.2.3 dan 2.3. Hasilnya adalah *product backlog* yang disusun dari 54 kebutuhan fungsional pada Tabel 2.5, beserta jadwal kegiatan pada subbab 1.5. KaLab berperan sebagai *product owner* yang menentukan prioritas, sedangkan penulis berperan sebagai pengembang sekaligus *scrum master*.

Tahap *Scrum* terdiri atas empat *sprint* berdurasi satu bulan. Setiap *sprint* diawali *sprint planning* untuk memilih pekerjaan dari *product backlog* menjadi *sprint backlog*, dilanjutkan penyesuaian desain bila perlu, implementasi, dan pengujian *black box*. Kemajuan dan hambatan dibahas dalam pertemuan rutin bersama anggota kelompok, terutama yang menyangkut *addon* inti. Setiap *sprint* diakhiri *sprint review* bersama KaLab atau laboran, yang masukannya dipakai untuk memperbarui *product backlog*, lalu *sprint retrospective* untuk mengevaluasi cara kerja sebelum *sprint* berikutnya dimulai.

Tahap *Fall* berupa pengujian akhir dan penyerahan. Setelah *sprint* keempat, seluruh modul diuji sesuai subbab 2.4 di lingkungan uji yang terpisah dari data operasional, lalu modul yang lolos pengujian diserahkan sebagai *addon* yang siap dipasang bersama laporan penelitian.

Pembagian *sprint* mengikuti ketergantungan antarbagian sistem. *Sprint* pertama membangun data bersama (mata kuliah, kelas, dan sesi), impor jadwal, dan penetapan jadwal, karena seluruh area lain bergantung pada sesi. *Sprint* kedua membangun pemakaian laboratorium, perubahan sesi, versi modul, dan pemeriksaan kesiapan. *Sprint* ketiga membangun jurnal sesi beserta verifikasinya dan penilaian kelas. *Sprint* keempat membangun survei kepuasan, evaluasinya, status monev, dan laporan bukti. Pada keempatnya, kebutuhan lapis Inti dikerjakan lebih dahulu dan kebutuhan lapis Pelengkap menyusul bila waktunya cukup, sehingga setiap kriteria instrumen tetap dapat dibuktikan.

Rencana cadangan disiapkan untuk tiga ketergantungan pada modul lain. Pertama, penetapan jadwal mewarisi *mixin* pengesahan pada labfik\_core yang dirancang modul Tata Kelola. Bila *mixin* tersebut belum tersedia pada awal *sprint* pertama, penulis membangunnya bersama kelompok sesuai kontrak antarmuka, karena labfik\_core dibangun bersama. Kedua, pencocokan penugasan petugas dengan presensi pada jurnal sesi membaca data modul SDM. Bila labfik\_sdm belum dapat dipasang sampai *sprint* ketiga, fitur lapis Pelengkap ini ditunda dan ketergantungan pada labfik\_sdm dilepas sementara, sedangkan presensi petugas tetap dicatat pada jurnal sesi sehingga PKG-18 tetap dapat dihitung. Ketiga, daftar bahan pada versi modul merujuk master bahan yang diusulkan kelompok Aset dan Keselamatan. Bila master tersebut belum tersedia, bahan dicatat sebagai nama dan satuan pada versi modul sehingga PKG-17 tetap dapat diperiksa, sedangkan peringatan ketersediaan alat, yang termasuk lapis Pelengkap, ditunda.

Rancangan proyek ini memakai pendekatan tidak terstruktur dengan UML, yang disusun dengan analisis dan desain berorientasi objek menurut Wazlawick (2024). Pendekatan ini dipilih karena Odoo menyusun data dan perilakunya sebagai kelas Python yang dapat diwarisi, sehingga model rancangan dapat diterjemahkan langsung menjadi model Odoo. Setiap langkah memakai hasil langkah sebelumnya: analisis kriteria setiap indikator dan studi dokumen, kebutuhan sistem, proses bisnis *to-be* dengan *activity diagram* dan *state machine diagram*, *use case* yang diturunkan dari tugas pengguna dan peristiwa perubahan status, rincian alur *use case* untuk menemukan aturan bisnis, *design class diagram* dengan *method*, arah asosiasi, tipe *field* Odoo, dan pewarisan, serta desain antarmuka yang diturunkan dari kelas *view*. Dengan urutan ini, setiap kelas pada rancangan akhir dapat ditelusuri kembali ke proses bisnis dan kriteria instrumen.

### **2.2.5.	Platform dan Modul yang Diperluas**

Sistem dibangun di atas Odoo 17 Community berlisensi LGPL-3 dengan mengutamakan perluasan *addon* bawaan sebelum membuat model baru. *Addon* hr diperluas untuk mencatat dosen, laboran, dan asisten sebagai pegawai, sehingga hak memutuskan dapat ditentukan oleh jabatan. *Addon* mail dipakai untuk riwayat perubahan dan notifikasi. *Addon* survey dipakai untuk survei kepuasan karena sudah menyediakan formulir publik tanpa akun dan rekap jawaban, sehingga modul ini cukup menambahkan aspek, populasi, target respons, dan penetapan survei. OpenEduCat tidak dipakai agar *addon* inti cukup bergantung pada hr dan mail dan data mahasiswa tidak perlu disimpan di sistem laboratorium. Tampilan Gantt hanya tersedia di Odoo Enterprise, sehingga jadwal ditampilkan dengan tampilan kalender.

## **2.3.	Rancangan Proyek**

Rancangan disusun mengikuti urutan pada subbab 2.2.4, sehingga setiap elemen rancangan dapat ditelusuri kembali ke proses bisnis dan kriteria instrumen. Seluruh diagram digambar dengan notasi UML dalam gaya hitam-putih.

### **2.3.1.	Proses Bisnis**

Pemodelan proses bisnis bertujuan memahami lingkungan tempat sistem akan dipakai, sehingga kebutuhan dan *use case* dapat diturunkan darinya (Wazlawick, 2024). *Activity diagram* dipakai untuk proses yang melibatkan lebih dari satu aktor dan bercabang, dengan satu lajur (*swimlane*) per aktor ditambah lajur Sistem. Tugas dibedakan dengan *stereotype* «user» untuk tugas aktor dengan sistem, «service» untuk tugas otomatis oleh sistem, «manual» untuk tugas di luar sistem, dan «call behavior» untuk tugas yang memanggil *activity diagram* lain. *State machine diagram* menggambarkan status sebuah objek bisnis dan peristiwa yang memindahkannya dengan pola peristiwa \[kondisi\] / efek. Keadaan yang dapat dihitung dari data lain, seperti sudah dipublikasikan atau terlewat, diperlakukan sebagai atribut turunan, bukan status tersendiri, sehingga jumlah status tetap sedikit dan sama dengan yang dibaca modul lain.

Modul ini memiliki lima *activity diagram* (A1–A5) dan tiga *state machine diagram* (S1–S3). Data yang hanya dikelola tanpa alur bertahap, seperti mata kuliah dan kelas, tidak digambarkan. Penilaian individual (PKG-19) juga tidak memiliki *activity diagram*, karena penilaian dikerjakan dosen di LeADS dan sistem hanya mencatat tautan bukti serta rekap kelengkapan per kelas dalam satu langkah.

#### **2.3.1.1.	Activity Diagram Persiapan Jadwal dan Modul**

Sebelum semester dimulai, jadwal sesi disusun dan disahkan, dan modul yang berlaku diterbitkan, seperti pada Gambar 2.3.

[gambar]

Gambar 2.3 *Activity Diagram* Persiapan Jadwal dan Modul

Berdasarkan Gambar 2.3, persiapan berjalan dalam dua jalur paralel. Pada jalur pertama, laboran melengkapi kolom ruang pada berkas jadwal kelas dari fakultas sesuai pemetaan kelas ke ruang, yang menurut KaLab menjadi tugas laboratorium (P2), lalu mengimpornya. Sistem membangkitkan sesi bertanggal dan memeriksa bentrok ruang; bila bentrok, laboran menyampaikannya kepada fakultas dan jadwal disusun ulang. Bila tidak, sistem memeriksa kapasitas ruang terhadap jumlah mahasiswa, lalu laboran menyusun penetapan jadwal periode yang disahkan pejabat berwenang melalui alur pengesahan modul Tata Kelola, yang dipanggil dengan «call behavior». Karena pejabat pengesah jadwal masih perlu dikonfirmasi, peran ini untuk sementara diberikan kepada KaLab dan dapat diganti melalui data wewenang jabatan tanpa mengubah rancangan. Setelah disahkan, seluruh sesi periode itu terbaca sudah dipublikasikan. Pada jalur kedua, dosen koordinator mata kuliah menerbitkan versi modul berisi berkas, rubrik, daftar perangkat lunak, daftar bahan per pertemuan beserta jumlah per mahasiswa, dan catatan revisi untuk versi kedua dan seterusnya; penerbitan ini sekaligus menjadi persetujuan modul. Diagram ini menghasilkan bukti PKG-15: jadwal disahkan dan dipublikasikan sebelum sesi (C1), tanpa bentrok (C2), sesuai kapasitas (C3), dan modul berlaku tersedia sebelum sesi (C4).

#### **2.3.1.2.	Activity Diagram Pemakaian Laboratorium**

Pemakaian ruang laboratorium di luar praktikum terjadwal perlu tercatat dan disetujui agar tidak bentrok, seperti pada Gambar 2.4.

[gambar]

Gambar 2.4 *Activity Diagram* Pemakaian Laboratorium

Berdasarkan Gambar 2.4, pengguna laboratorium yang tidak memiliki akun menyampaikan permintaan, misalnya melalui formulir peminjaman ruang di situs FIK, lalu laboran mencatatnya beserta jumlah peserta dan kebutuhan fasilitas. Sistem memeriksa bentrok dengan sesi praktikum dan pemakaian lain yang sudah disetujui, sedangkan kelebihan kapasitas hanya diberi peringatan. KaLab menyetujui atau menolak pengajuan; persetujuan disertai pemeriksaan bentrok ulang, dan penolakan wajib beralasan. Bila disetujui, jadwal terpadu ruang diperbarui dan laboran menyampaikan keputusan kepada pemohon. Diagram ini mendukung PKG-15 C2, karena laporan jadwal memuat praktikum dan kegiatan lain dalam satu daftar dan penolakan karena bentrok menjadi rekaman konflik yang tertangani.

#### **2.3.1.3.	Activity Diagram Pelaksanaan Sesi**

Satu sesi praktikum, mulai dari pemeriksaan kesiapan sampai verifikasi jurnal, digambarkan pada Gambar 2.5.

[gambar]

Gambar 2.5 *Activity Diagram* Pelaksanaan Sesi

Berdasarkan Gambar 2.5, sesi daring langsung menuju pelaksanaan karena tidak memakai ruang, sedangkan untuk sesi luring laboran memulai pemeriksaan kesiapan sebelum jam mulai. Sistem membuat butir dari kategori tetap (stasiun kerja, jaringan, listrik, proyektor dan audio) serta dari kebutuhan perangkat lunak dan bahan untuk pertemuan itu pada versi modul yang berlaku. Laboran, sebagai petugas yang diberi kewenangan, mengisi hasil setiap butir dan menetapkan keputusannya; penggantian bahan disetujui dosen kelas terlebih dahulu; selama persetujuan ditunggu, keputusan siap belum dapat ditetapkan. Bila keputusannya tunda, laboran mengajukan perubahan sesi dengan memanggil A4, dan penundaan baru berlaku setelah KaLab menyetujuinya; bila ditolak, laboran memperbarui pemeriksaan yang sama. Bila siap, praktikum dilaksanakan di luar sistem. Sesudah sesi, Pengisi Jurnal, yaitu asisten atau dosen yang hadir, atau petugas yang ditunjuk untuk kelas tanpa asisten, mengisi jurnal, presensi petugas, dan *log book*, lalu mengirimkannya. Sistem memvalidasi jurnal, kemudian dosen kelas memeriksanya: bila sesuai, jurnal diverifikasi dan sesi menjadi Terlaksana; bila tidak sesuai, jurnal dikembalikan dengan alasan untuk diperbaiki dan dikirim ulang tanpa dihapus. Jurnal yang dikirim dosen kelas itu sendiri langsung terverifikasi. Diagram ini menghasilkan bukti PKG-16 S1–S4 untuk sesi luring, PKG-17 B1–B3 untuk sesi luring yang modulnya mencantumkan bahan pada pertemuan itu, dan PKG-18 C1–C5.

#### **2.3.1.4.	Activity Diagram Perubahan Sesi**

Jadwal sesi berlaku tetap kecuali ada perubahan yang diajukan dan disetujui, baik dari keputusan tunda pada pemeriksaan kesiapan maupun dari dosen pengampu yang memindahkan jadwal atau mengubah sesi menjadi daring, seperti pada Gambar 2.6.

[gambar]

Gambar 2.6 *Activity Diagram* Perubahan Sesi

Berdasarkan Gambar 2.6, pengaju, yaitu dosen pengampu, Pengisi Jurnal, atau laboran, mengajukan perubahan, lalu KaLab menyetujui atau menolaknya. Untuk perubahan dengan sesi pengganti, sistem memeriksa bentrok pada waktu pengganti dan membangkitkan sesi pengganti yang merujuk sesi asal. Untuk perubahan tanpa pengganti, sesi dibatalkan atau tetap dilaksanakan secara daring. Dengan alur ini, sesi yang diganti dapat ditelusuri ke penggantinya dan sesi yang dibatalkan memiliki keputusan tercatat, yang keduanya dibutuhkan untuk menghitung keterlaksanaan PKG-18.

#### **2.3.1.5.	Activity Diagram Survei Kepuasan**

Survei kepuasan dilaksanakan sekali setiap periode dan dilanjutkan dengan evaluasi serta rencana tindak lanjut, seperti pada Gambar 2.7.

[gambar]

Gambar 2.7 *Activity Diagram* Survei Kepuasan

Berdasarkan Gambar 2.7, KaLab menyusun lalu menetapkan survei periode. Sistem memeriksa kelengkapannya, yaitu enam aspek instrumen, butir terbuka, populasi, dan target respons, dan menolak survei yang belum lengkap. Survei yang ditetapkan menunggu tanggal buka, diisi responden tanpa nama selama dibuka, dan direkap per aspek setelah ditutup. KaLab mencatat evaluasi yang memuat kesimpulan keenam aspek dan rencana tindak lanjut sehingga kriteria K1–K3 lengkap. Pada periode berikutnya, setelah survei periode itu dievaluasi, KaLab menilai efektivitas tindak lanjut sebelumnya sehingga K4 lengkap. Sistem hanya menunjukkan kriteria tertinggi yang datanya lengkap, sedangkan skor akhir ditetapkan penilai.

#### **2.3.1.6.	State Machine Diagram Sesi**

Sesi adalah objek utama modul ini dan juga dibaca modul lain. Statusnya digambarkan pada Gambar 2.8.

[gambar]

Gambar 2.8 *State Machine Diagram* Sesi

Berdasarkan Gambar 2.8, sesi hanya memiliki tiga status, yaitu Terjadwal, Terlaksana, dan Batal, sesuai kontrak data bersama, yaitu kesepakatan kelompok tentang isi data inti yang dipakai semua modul. Sesi Terjadwal dibangkitkan dari jadwal kelas (A1) atau sebagai pengganti (A4). Sesi menjadi Terlaksana ketika jurnalnya diverifikasi dosen kelas, dengan syarat jadwal periodenya sudah dipublikasikan; jurnal yang baru dikirim belum dihitung terlaksana. Sesi menjadi Batal ketika perubahan sesi disetujui, baik dengan maupun tanpa pengganti, sedangkan perubahan ke moda daring hanya memperbarui moda. Keadaan lain dihitung dari data: sudah dipublikasikan bila penetapan jadwalnya disahkan, ditunda bila ada pengajuan perubahan yang belum diputuskan, terlewat bila tanggalnya lewat tanpa jurnal, dan diganti bila dirujuk sesi lain sebagai sesi asal. Karena itu, pencabutan jadwal atau penolakan perubahan tidak perlu mengubah status sesi. Sesi Terjadwal hanya dapat dihapus, misalnya saat jadwal diimpor ulang, selama penetapan jadwalnya belum diajukan atau disahkan dan sesi itu belum dirujuk rekaman lain (aturan bisnis AB-PRK-04 pada Tabel 2.11). Agar tidak ada perpindahan yang terlewat, setiap pasangan status diperiksa dalam tabel status × transisi (Wazlawick, 2024\) pada Tabel 2.8.

Tabel 2.8 Status × Transisi Sesi

| Dari \\ Ke | Terjadwal | Terlaksana | Batal |
| :---- | :---- | :---- | :---- |
| (awal) | bangkitkan; bangkitkan pengganti | — | — |
| Terjadwal | perubahan disetujui \[daring\] / ubah moda | verifikasi jurnal \[jurnal valid dan sudah dipublikasikan\] | perubahan disetujui \[dengan pengganti atau batal\] |
| Terlaksana | Tidak diizinkan: jurnal yang sudah diverifikasi bersifat final | — | — |
| Batal | Tidak diizinkan: perubahan berikutnya diajukan pada sesi penggantinya | — | — |

#### **2.3.1.7.	State Machine Diagram Pengajuan**

Pengajuan pemakaian laboratorium (A2) dan perubahan sesi (A4) memiliki pola persetujuan yang sama, sehingga digambarkan dalam satu diagram pada Gambar 2.9.

[gambar]

Gambar 2.9 *State Machine Diagram* Pengajuan

Berdasarkan Gambar 2.9, pengajuan dimulai dengan status Diajukan. Pengajuan menjadi Disetujui bila disetujui KaLab dan tetap tidak bentrok saat diputuskan, menjadi Ditolak bila ditolak KaLab dengan alasan, atau menjadi Ditarik bila pengaju menariknya sebelum diputuskan. Transisi tarik kembali ditemukan melalui tabel status × transisi. Ketiganya adalah status akhir; pengajuan yang ditolak tidak diajukan ulang, tetapi dibuat pengajuan baru agar riwayat penolakannya tetap ada. Diagram tunggal ini diwujudkan sebagai satu *mixin* pada subbab 2.3.4, sehingga aturan persetujuan cukup ditulis sekali.

#### **2.3.1.8.	State Machine Diagram Survei Kepuasan**

Status survei kepuasan berkaitan langsung dengan kriteria berurutan K1–K4 PKG-20, seperti pada Gambar 2.10.

[gambar]

Gambar 2.10 *State Machine Diagram* Survei Kepuasan

Berdasarkan Gambar 2.10, survei dibuat berstatus Draf dan menjadi Ditetapkan bila mencakup enam aspek, memiliki butir terbuka, populasi, dan target respons, serta ditetapkan pejabat berwenang; pada titik ini data K1 dan K2 lengkap. Sebelum tanggal buka, penetapan masih dapat dibatalkan sehingga survei kembali ke Draf. Setelah tanggal tutup dan bila ada respons, evaluasi dan rencana tindak lanjut dicatat sehingga survei menjadi Dievaluasi dan K3 lengkap. Survei menjadi Siklus Selesai setelah efektivitas seluruh tindak lanjutnya dinilai pada periode berikutnya, dan K4 lengkap. Keadaan belum dibuka, sedang dibuka, atau sudah ditutup dihitung dari tanggal buka dan tutup.

### **2.3.2.	Use Case**

*Use case* adalah satu proses yang dikerjakan aktor bersama sistem dalam satu sesi kerja dan menghasilkan hasil yang utuh bagi aktor tersebut (Wazlawick, 2024), sehingga langkah seperti masuk ke sistem bukan *use case*. *Use case* modul ini diturunkan dari tugas «user» pada *activity diagram* dan peristiwa pengubah status pada *state machine diagram*. Tugas berurutan oleh satu aktor tanpa jeda digabung menjadi satu *use case*, sedangkan tugas yang dapat dikerjakan pada hari lain atau oleh aktor lain dipisah. *Use case* yang hanya mengelola data diberi *stereotype* «CRUDL» dan yang hanya menampilkan data diberi «report». Relasi «include» dan «extend» tidak dipakai karena setiap *use case* berdiri sendiri dan urutannya sudah digambarkan pada *activity diagram*.

#### **2.3.2.1.	Aktor**

Aktor adalah peran yang berinteraksi langsung dengan sistem, bukan jabatan. Aktor modul ini ditunjukkan pada Tabel 2.9.

Tabel 2.9 Aktor Sistem

| Aktor | Jenis | Keterangan |
| :---- | :---- | :---- |
| Petugas Praktikum | Abstrak | Orang yang bertugas pada satu sesi: mengisi jurnal, mengajukan perubahan, dan membaca modul |
| Asisten | Manusia, turunan Petugas Praktikum | Asisten praktikum yang bertugas pada kelas yang diasistensi |
| Dosen | Manusia, turunan Petugas Praktikum | Dosen koordinator mata kuliah yang menerbitkan modul, atau dosen kelas yang menyetujui substitusi bahan, memverifikasi jurnal, dan menautkan bukti penilaian |
| Laboran | Manusia, turunan Petugas Praktikum | Laboran atau teknisi yang mengimpor jadwal, mencatat pemakaian laboratorium, dan memeriksa kesiapan; hak aksesnya dapat diberikan kepada admin atau sekretariat laboratorium |
| KaLab | Manusia | Kepala Laboratorium yang memutuskan pengajuan, mengelola survei dan pengaturan, serta membaca status monev |
| Responden | Manusia, tanpa akun | Praktikan, dosen, asisten, atau pengguna ruang yang mengisi survei tanpa nama |

Petugas Praktikum adalah aktor abstrak yang diturunkan ke Asisten, Dosen, dan Laboran; pada *activity diagram* perannya ditulis sebagai Pengisi Jurnal dan Pengaju. Pengguna laboratorium di luar praktikum bukan aktor karena tidak memiliki akun; permintaannya dicatat laboran. Tim jadwal fakultas, pejabat penanda tangan, penilai monev, serta LeADS, SIAKAD, dan SIMPEL juga bukan aktor karena tidak berinteraksi langsung dengan sistem. Tidak ada aktor penjadwal waktu, karena keadaan yang bergantung pada waktu, seperti sesi terlewat atau survei sedang dibuka, dihitung saat dibaca. Diagram *use case* dibagi menjadi tiga gambar menurut area.

#### **2.3.2.2.	Use Case Diagram Jadwal, Modul, dan Pemakaian Laboratorium**

Paket Jadwal, Modul, dan Pemakaian Lab ditunjukkan pada Gambar 2.11.

[gambar]

Gambar 2.11 *Use Case Diagram* Jadwal, Modul, dan Pemakaian Laboratorium

Berdasarkan Gambar 2.11, laboran mengelola mata kuliah dan kelas, mengimpor jadwal yang sekaligus membangkitkan sesi, dan menyusun penetapan jadwal. Pengajuan dan pengesahan penetapan jadwal memakai *use case* pengesahan dokumen modul Tata Kelola, sehingga tidak dibuat ulang.

#### **2.3.2.3.	Use Case Diagram Kesiapan dan Pelaksanaan Sesi**

Paket Kesiapan dan Pelaksanaan Sesi beserta hierarki aktor Petugas Praktikum ditunjukkan pada Gambar 2.12.

[gambar]

Gambar 2.12 *Use Case Diagram* Kesiapan dan Pelaksanaan Sesi

Berdasarkan Gambar 2.12, keputusan tunda pada pemeriksaan kesiapan tidak dihubungkan dengan «include», karena pengajuan perubahan (UC-PRK-14) adalah *use case* tersendiri yang juga dapat dilakukan tanpa pemeriksaan kesiapan. Asisten, Dosen, dan Laboran adalah turunan aktor abstrak Petugas Praktikum, sehingga ketiganya dapat mengerjakan seluruh *use case* Petugas Praktikum.

#### **2.3.2.4.	Use Case Diagram Penilaian, Kepuasan, dan Status Monev**

Paket Penilaian Individual, Kepuasan Pengguna, dan Status Monev ditunjukkan pada Gambar 2.13.

[gambar]

Gambar 2.13 *Use Case Diagram* Penilaian, Kepuasan, dan Status Monev

Pada Gambar 2.13, impor nilai per praktikan (UC-PRK-18) dihapus karena nilai individu tidak disalin ke sistem laboratorium, dan nomornya tidak dipakai ulang. Secara keseluruhan terdapat 28 *use case*, terdiri atas 25 lapis Inti dan 3 lapis Pelengkap (UC-PRK-09, 16, dan 21).

#### **2.3.2.5.	Deskripsi Use Case**

Deskripsi *use case* selain «CRUDL» dan «report» ditunjukkan pada Tabel 2.10. Syarat bahwa pengguna sudah masuk dan berhak berlaku bagi semuanya, kecuali pengisian survei (UC-PRK-22) yang justru tanpa akun, sehingga tidak ditulis lagi, sedangkan penyebab kegagalan dicatat sebagai aturan bisnis (subbab 2.3.3).

Tabel 2.10 Deskripsi *Use Case*

| *Use Case* (Aktor) | Tujuan | Pascakondisi |
| :---- | :---- | :---- |
| UC-PRK-03 Impor Jadwal Kelas (Laboran) | Membangkitkan sesi bertanggal semua kelas satu periode dari berkas jadwal fakultas | Mata kuliah dan kelas tercatat; 16 sesi Terjadwal per kelas; peringatan kapasitas ditampilkan |
| UC-PRK-04 Susun Penetapan Jadwal (Laboran) | Menyiapkan dokumen jadwal periode untuk disahkan | Penetapan Jadwal berstatus Draf; diajukan dan disahkan melalui *use case* Tata Kelola |
| UC-PRK-05 Terbitkan Versi Modul (Dosen koordinator) | Menyediakan modul berlaku yang disetujui sebelum sesi | Versi baru berlaku; versi lama Diganti |
| UC-PRK-06 Baca Modul Berlaku (Petugas Praktikum) | Membaca modul berlaku untuk mata kuliah yang diampu, diasistensi, atau diperiksa kesiapannya | Data tidak berubah |
| UC-PRK-07 Ajukan Pemakaian Lab (Laboran) | Mencatat permintaan pemakaian ruang di luar praktikum | Pengajuan Diajukan; kelebihan kapasitas diberi peringatan; KaLab diberi tahu |
| UC-PRK-08 Putuskan Pemakaian Lab (KaLab) | Menyetujui atau menolak pemakaian ruang | Pengajuan Disetujui dan masuk jadwal terpadu, atau Ditolak dengan alasan |
| UC-PRK-09 Tarik Pengajuan (Petugas Praktikum) | Membatalkan pengajuan sebelum diputuskan | Pengajuan Ditarik |
| UC-PRK-11 Periksa Kesiapan Sesi (Laboran) | Menyatakan alat, perangkat lunak, utilitas, dan bahan siap sebelum sesi | Butir dan keputusan tercatat; keputusan siap menunggu persetujuan penggantian bahan; bila tunda, laboran melanjutkan ke UC-PRK-14 |
| UC-PRK-12 Setujui Substitusi Bahan (Dosen kelas) | Mengesahkan bahan pengganti pada kelas yang diampu | Substitusi disetujui; butir bahan dapat dinyatakan baik |
| UC-PRK-13 Kirim Jurnal Sesi (Petugas Praktikum) | Merekam pelaksanaan sesi | Jurnal Terkirim dan menunggu verifikasi, atau langsung Diverifikasi bila dikirim dosen kelas; penanda terlambat dan petugas tercatat |
| UC-PRK-14 Ajukan Perubahan Sesi (Petugas Praktikum) | Meminta sesi dipindah, dijadikan daring, atau dibatalkan | Perubahan Diajukan; sesi terbaca ditunda; KaLab diberi tahu |
| UC-PRK-15 Putuskan Perubahan Sesi (KaLab) | Memutuskan perubahan dan membangkitkan sesi pengganti | Sesi asal Batal dengan atau tanpa pengganti, atau tetap Terjadwal bermoda daring; atau perubahan Ditolak dengan alasan |
| UC-PRK-29 Verifikasi Jurnal Sesi (Dosen kelas) | Memastikan jurnal sesuai pelaksanaan sebelum sesi dihitung terlaksana | Jurnal Diverifikasi dan sesi Terlaksana, atau jurnal kembali ke Draf dengan alasan |
| UC-PRK-17 Catat Penilaian Kelas (Dosen, Laboran) | Menautkan bukti penilaian individual kelas | Tautan LeADS tercatat, beserta rekap kelengkapan bila dilampirkan |
| UC-PRK-19 Susun Survei Kepuasan (KaLab) | Menyusun survei periode | Survei Draf dengan butir beraspek |
| UC-PRK-20 Tetapkan Survei Kepuasan (KaLab) | Menetapkan survei sebelum dibuka | Survei Ditetapkan; tautan pengisian tersedia |
| UC-PRK-21 Batalkan Penetapan Survei (KaLab) | Membatalkan penetapan survei yang belum dibuka | Survei kembali Draf |
| UC-PRK-22 Isi Survei Kepuasan (Responden) | Memberi penilaian kepuasan selama survei dibuka | Respons anonim tercatat |
| UC-PRK-23 Catat Evaluasi Survei (KaLab) | Menganalisis hasil survei dan menetapkan tindak lanjut | Evaluasi dan rencana tindak lanjut tercatat; survei Dievaluasi; K1–K3 terhitung |
| UC-PRK-24 Nilai Efektivitas Tindak Lanjut (KaLab) | Menilai apakah tindak lanjut memperbaiki aspek yang dinilai | Setiap tindak lanjut dinilai; survei Siklus Selesai; K4 terhitung |
| UC-PRK-27 Terbitkan Laporan Bukti (KaLab) | Menghasilkan laporan resmi per indikator untuk penilai | Laporan bukti periode tersedia; data tidak berubah |

*Use case* «CRUDL» dan «report» memakai satu pola bersama (Wazlawick, 2024). Pada «CRUDL», aktor membuat, membaca, mengubah, menghapus, atau menyaring data, dan penghapusan ditolak bila data masih dirujuk data lain; *use case* ini adalah Kelola Mata Kuliah (UC-PRK-01), Kelola Kelas (UC-PRK-02), dan Kelola Pengaturan Praktikum (UC-PRK-28). Pada «report», aktor memilih saringan dan sistem menampilkan isi laporan tanpa mengubah data; *use case* ini adalah Lihat Laporan Jadwal (UC-PRK-10) yang memuat jadwal terpadu dan rekaman konflik, Lihat Laporan Pelaksanaan (UC-PRK-16), Lihat Laporan Survei (UC-PRK-25), dan Lihat Status Monev Praktikum (UC-PRK-26).

### **2.3.3.	Aturan Bisnis**

Aturan bisnis adalah ketentuan yang harus dipenuhi agar *use case* dapat diselesaikan dan yang, bila dilanggar, membuat sistem menolak atau mengembalikan masukan aktor. Aturan disusun dari kriteria instrumen dan rincian alur, lalu diberi kode AB-PRK agar dapat dirujuk dari *use case*, rancangan kelas, dan skenario pengujian, seperti pada Tabel 2.11. Aturan pengesahan jadwal tidak ditulis ulang karena memakai aturan pengesahan dokumen modul Tata Kelola. Nomor AB-PRK-24 dan 25 tidak dipakai karena aturan impor nilai dihapus bersama kebutuhannya.

Tabel 2.11 Katalog Aturan Bisnis

| Kode | Aturan | Dasar |
| :---- | :---- | :---- |
| AB-PRK-01 | Sesi luring yang tidak Batal dan pemakaian laboratorium yang Disetujui tidak boleh memakai ruang yang sama pada waktu yang beririsan, baik antarsesi, antarpemakaian, maupun antara keduanya; sesi daring tidak memakai ruang | PKG-15 C2 |
| AB-PRK-02 | Satu sesi asli untuk setiap pasangan kelas dan pertemuan; setiap kelas dibangkitkan 16 pertemuan, dengan pertemuan 8 berjenis UTS dan pertemuan 16 berjenis UAS | Kontrak data bersama |
| AB-PRK-03 | Bila jumlah mahasiswa kelas atau jumlah peserta pemakaian melebihi kapasitas ruang, sistem memberi peringatan; sesi tetap tersimpan tetapi tidak memenuhi C3 | PKG-15 C3 |
| AB-PRK-04 | Impor jadwal hanya dapat dilakukan selama periode itu tidak memiliki penetapan jadwal yang Diajukan atau Disahkan; sesi yang sudah dirujuk rekaman lain, seperti jurnal, pemeriksaan kesiapan, atau perubahan sesi, tidak diganti maupun digandakan | PKG-15 C1 |
| AB-PRK-05 | Paling banyak satu penetapan jadwal aktif per periode, dan penetapan hanya dapat diajukan bila setiap kelas periode itu memiliki sesi, jumlah mahasiswa, dan dosen kelas | PKG-15 C1 |
| AB-PRK-06 | Sesi terbaca sudah dipublikasikan bila penetapan jadwal periodenya Disahkan; tanggal publikasi suatu sesi adalah tanggal pengesahan pertama sejak sesi itu dibangkitkan, sehingga pencabutan dan pengesahan ulang tidak mengubah sesi yang tidak diganti | PKG-15 C1 |
| AB-PRK-07 | Hanya satu versi modul berlaku per mata kuliah per periode; versi lama menjadi Diganti saat versi baru terbit | PKG-15 C4 |
| AB-PRK-08 | Versi modul hanya dapat terbit bila memiliki berkas atau tautan LeADS dan nomor versi yang unik; versi kedua dan seterusnya wajib memiliki catatan revisi; isinya terkunci setelah terbit | PKG-15 C4, PKG-19 P2 |
| AB-PRK-09 | Versi modul diterbitkan dosen koordinator mata kuliah, atau dosen kelas bila koordinator belum tercatat; penerbit dan tanggal terbit menjadi catatan persetujuan modul | Arahan KaLab (P4, P5) |
| AB-PRK-10 | Pengajuan diputuskan pemegang wewenang, yaitu KaLab untuk sementara; penolakan wajib beralasan | PKG-15 C2, PKG-18 C2, arahan KaLab (P19) |
| AB-PRK-11 | Pengajuan hanya dapat ditarik pengajunya selama Diajukan | Tabel status × transisi |
| AB-PRK-12 | Perubahan hanya untuk sesi Terjadwal yang belum memiliki jurnal, diperiksa saat diajukan dan saat diputuskan; perubahan berjenis pindah wajib menyertakan usulan waktu dan ruang pengganti yang memenuhi AB-PRK-01 | PKG-18 C2 |
| AB-PRK-13 | Satu pemeriksaan kesiapan per sesi luring yang sudah dipublikasikan; sesi daring tidak diperiksa karena tidak memakai ruang; pemeriksaan yang dicatat pada atau setelah jam mulai tetap tersimpan tetapi tidak memenuhi S1; bila penundaan ditolak, pemeriksaan yang sama diperbarui | PKG-16 S1 |
| AB-PRK-14 | Butir perangkat lunak dibentuk dari versi modul, sedangkan butir bahan hanya dari bahan yang tercantum untuk pertemuan sesi itu; perangkat lunak berbayar wajib bertanda lisensi sah; data alat bersama hanya menjadi peringatan dan isian awal | PKG-16 S2–S3, PKG-17 B1 |
| AB-PRK-15 | Keputusan siap atau siap setelah perbaikan hanya dapat ditetapkan bila tidak ada butir bermasalah dan tidak ada penggantian bahan yang menunggu persetujuan | PKG-16 S4 |
| AB-PRK-16 | Penggantian bahan wajib mencatat bahan pengganti dan alasannya, dan baru sah setelah disetujui dosen kelas | PKG-17 B3 |
| AB-PRK-17 | Satu jurnal per sesi Terjadwal yang sudah dipublikasikan dan berlangsung; jurnal yang dikembalikan diperbaiki, bukan dibuat baru | PKG-18 C1 |
| AB-PRK-18 | Jam selesai aktual harus setelah jam mulai | PKG-18 C3 |
| AB-PRK-19 | Jurnal hanya dapat dikirim bila memuat presensi dosen (serta laboran bila sesi luring dan asisten bila sesi berasisten), jumlah praktikan hadir, topik, versi modul yang dipakai, dan minimal satu entri *log book* | PKG-18 C4–C5 |
| AB-PRK-20 | Petugas hadir yang tidak ada di penugasan, atau ditugaskan tetapi tidak hadir, hanya ditandai | Pelengkap |
| AB-PRK-21 | Jurnal yang dikirim melewati batas hari setelah sesi ditandai terlambat | Pelengkap |
| AB-PRK-22 | Sesi memenuhi PKG-18 bila lolos C1–C5 pada Tabel 2.12 dengan durasi aktual tidak kurang dari ambang; sesi daring hanya sah bila pengaturan mengizinkan; sesi yang diganti dinilai dari sesi penggantinya, yang harus terlaksana sebelum periode berakhir | PKG-18 C2–C3 |
| AB-PRK-23 | Satu penilaian kelas per kelas dengan tautan LeADS wajib | PKG-19 |
| AB-PRK-26 | Survei hanya dapat ditetapkan bila keenam aspek memiliki butir, ada butir terbuka, populasi dan target respons terisi, tanggal buka setelah tanggal penetapan, tanggal tutup setelah tanggal buka, dan penetapnya berwenang; setelah ditetapkan, butir, populasi, dan target terkunci | PKG-20 K1–K2 |
| AB-PRK-27 | Penetapan survei hanya dapat dibatalkan sebelum dibuka | Tabel status × transisi |
| AB-PRK-28 | Respons anonim, tanpa nama, email, maupun akun, dan hanya diterima selama survei dibuka; pengisian dari akun yang sedang masuk ditolak | PKG-20 K3 |
| AB-PRK-29 | Evaluasi hanya dicatat setelah tanggal tutup dan ada respons, satu per survei, serta memuat kesimpulan keenam aspek dan minimal satu tindak lanjut; setiap tindak lanjut wajib memiliki aspek, prioritas, tindakan, penanggung jawab, dan tenggat | PKG-20 K3–K4 |
| AB-PRK-30 | Efektivitas tindak lanjut hanya dinilai bila survei periode berikutnya sudah dievaluasi | PKG-20 K4 |
| AB-PRK-31 | Rekaman bukti tidak dapat dihapus, hanya dikoreksi dengan jejak, dan jurnal hanya dikoreksi selama Draf; master hanya dapat dihapus bila belum dirujuk sesi | KNF-PRK-07 |
| AB-PRK-32 | Persentase PKG-15 sampai PKG-18 per periode adalah jumlah sesi yang memenuhi dibagi jumlah sesi pembagi sampai tanggal acuan laporan. Pembaginya adalah sesi rencana tanpa sesi pengganti (PKG-15 dan PKG-18), sesi luring yang Terlaksana (PKG-16), dan sesi luring Terlaksana yang modulnya mencantumkan bahan untuk pertemuan itu (PKG-17, tidak berlaku bila tidak ada); jumlah sesi daring yang tidak dihitung disebutkan pada laporan | PKG-15–18 |
| AB-PRK-33 | Persentase PKG-19 adalah jumlah kelas yang memiliki tautan penilaian dan rubrik dibagi seluruh kelas periode; bila ada rekap kelengkapan, sistem juga menampilkan persentase indikatif praktikan lengkap; skor ditetapkan penilai | PKG-19 |
| AB-PRK-34 | Kriteria tertinggi PKG-20 adalah kriteria K1–K4 tertinggi yang datanya lengkap secara berurutan pada satu survei; laporan suatu periode menampilkan survei periode itu dan periode sebelumnya, karena K4 baru dapat lengkap pada periode berikutnya; skor akhir ditetapkan penilai | PKG-20 |
| AB-PRK-35 | Jurnal Terkirim diverifikasi atau dikembalikan oleh dosen kelas sesi itu; pengembalian wajib beralasan, jurnal kembali ke Draf, dan riwayatnya tercatat; jurnal yang dikirim dosen kelas sendiri langsung Diverifikasi; sesi menjadi Terlaksana hanya saat jurnal Diverifikasi | PKG-18 C1, arahan KaLab (P11) |
| AB-PRK-36 | Rekap kelengkapan penilaian per kelas berisi berkas rekap dan jumlah praktikan yang dinilai lengkap, tidak melebihi jumlah mahasiswa kelas, dan tidak memuat NIM, nama, atau nilai individu | PKG-19 P1–P4, KNF-PRK-03 |

Pemeriksaan setiap kriteria untuk AB-PRK-32 sampai AB-PRK-34 ditunjukkan pada Tabel 2.12. Satu unit dinyatakan memenuhi bila seluruh kriteria indikatornya lolos, dan kriteria yang gagal ditampilkan beserta rekamannya. Keabsahan isi, seperti kesesuaian topik dengan tujuan sesi dan mutu analisis survei, tetap diperiksa penilai.

Tabel 2.12 Pemeriksaan Kriteria Instrumen

| PKG | Unit | Pemeriksaan Kriteria |
| :---- | :---- | :---- |
| PKG-15 | Sesi rencana | C1 penetapan jadwal Disahkan dan dipublikasikan sebelum sesi; C2 tidak ada sesi atau pemakaian lain yang beririsan di ruang itu (sesi daring dan Batal tidak memakai ruang); C3 jumlah mahasiswa tidak melebihi kapasitas ruang; C4 versi modul berlaku terbit sebelum sesi |
| PKG-16 | Sesi luring terlaksana | S1 diperiksa sebelum jam mulai; S2 semua butir selain bahan, termasuk keamanan listrik, baik atau diperbaiki sebelum sesi dan stasiun kerja berfungsi mencukupi; S3 perangkat lunak modul terpasang dan yang berbayar bertanda lisensi sah; S4 keputusan siap tercatat |
| PKG-17 | Sesi luring terlaksana berbahan | B1 setiap bahan untuk pertemuan itu diperiksa sebelum sesi; B2 jumlah, kondisi, label, dan masa berlaku sesuai; B3 penggantian disetujui dosen kelas |
| PKG-18 | Sesi rencana | C1 jurnal Diverifikasi; C2 sesi sesuai jadwal atau perubahannya disetujui, yang diperiksa dosen kelas saat verifikasi, dan sesi daring hanya bila pengaturan mengizinkan; C3 durasi tidak kurang dari ambang; C4 versi modul yang dipakai berlaku dan topik terisi; C5 presensi petugas, jumlah hadir, dan *log book* lengkap |
| PKG-19 | Kelas | Tautan penilaian LeADS dan rubrik tersedia; rekap kelengkapan memberi persentase indikatif praktikan |
| PKG-20 | Survei periode | K1 ditetapkan sebelum tanggal buka; K2 enam aspek, butir terbuka, dan target respons terisi; K3 ada respons, tingkat respons, dan kesimpulan keenam aspek; K4 setiap tindak lanjut dinilai setelah survei berikutnya dievaluasi |

### **2.3.4.	Design Class Diagram**

*Design class diagram* (DCD) memuat kelas yang akan dibangun beserta tipe atributnya, *method*, dan arah asosiasi, yang disusun dengan menambahkan *method* dari operasi sistem pada konsep hasil analisis dan memberi tanggung jawab kepada kelas yang memegang datanya (Wazlawick, 2024). Setiap kelas adalah model Odoo, setiap atribut adalah *field*, setiap asosiasi adalah *field* relasi (Many2one, One2many, dan Many2many), dan setiap aksi pada *use case* menjadi *method* atau fungsi bawaan ORM (*object-relational mapping*) Odoo. Perilaku yang sama pada beberapa kelas ditulis sekali melalui pewarisan (*inheritance*). Bentuknya dua, yaitu *mixin* (AbstractModel tanpa tabel yang dipakai kelas lain lewat \_inherit) dan penambahan langsung pada model Odoo atau model inti yang sudah ada. Rancangan juga memuat kelas *view*, yaitu tampilan Odoo yang menyajikan data model kepada pengguna. Hanya enam tampilan inti yang digambar, yaitu kalender sesi, *pivot* pelaksanaan, *kanban* pemakaian laboratorium, serta *form* pemeriksaan kesiapan, jurnal sesi, dan evaluasi survei; tampilan daftar dan *form* sederhana lainnya mengikuti pola bawaan Odoo. Gantt *view* tidak dipakai karena tidak tersedia pada Odoo 17 Community.

Pada diagram, *stereotype* «AbstractModel» menandai *mixin*, «Odoo» menandai model bawaan, «Core» menandai model bersama, «TransientModel» menandai formulir sementara, dan «SDM» menandai model modul SDM, sedangkan model milik modul ini tidak diberi *stereotype*. Label \[M\] menandai master dan \[T\] menandai transaksi. Tanda \+ menandai *method* publik dan \# *method* internal; {hook} diisi model turunan, dan «override» mengganti *method* bawaan. Kelas *view* diberi *stereotype* jenis *view* Odoo, yaitu «form», «kanban», «calendar», atau «pivot»; atributnya berisi *field* yang ditampilkan, operasinya adalah tombol layar yang menjalankan *method* model, sedangkan garis putus-putus «view» mengarah ke model sumber datanya. Panah terbuka menandai relasi antarmodel beserta multiplisitasnya, segitiga kosong menandai pewarisan, belah ketupat hitam menandai data anak yang ikut terhapus bersama induknya, dan garis putus-putus tanpa «view» menandai pembacaan data model lain. *View* mengenal modelnya, tetapi model tidak mengenal *view*.

#### **2.3.4.1.	Mixin dan Pengajuan**

*Mixin* pengajuan beserta pemakaian laboratorium dan perubahan sesi yang mewarisinya ditunjukkan pada Gambar 2.14.

[gambar]

Gambar 2.14 *Design Class Diagram* *Mixin* dan Pengajuan

Berdasarkan Gambar 2.14, pemakaian laboratorium dan perubahan sesi mewarisi labfik.praktikum.pengajuan.mixin sesuai *state machine diagram* pada Gambar 2.9. Urutan keputusan ditulis sekali sebagai *Template Method* action\_putuskan(), yaitu *method* yang menetapkan urutan langkah baku dan menyerahkan langkah yang berbeda kepada *method* *hook* model turunan (Gamma et al., 1994). Urutannya adalah memeriksa status Diajukan, memeriksa wewenang pemutus melalui jabatannya, mewajibkan alasan bila ditolak, menjalankan *hook* \_sebelum\_disetujui(), mencatat keputusan, menjalankan *hook* \_efek\_disetujui(), lalu mengirim notifikasi. Pada pemakaian laboratorium, *hook* pertama memeriksa bentrok dengan sesi luring dan pemakaian lain; pada perubahan sesi, *hook* pertama memastikan sesi asal masih Terjadwal tanpa jurnal dan waktu pengganti tidak bentrok, sedangkan *hook* kedua membangkitkan sesi pengganti, mengubah moda, atau membatalkan sesi asal. Karena model turunan tidak menulis ulang action\_putuskan(), pemeriksaan wewenang tidak dapat terlewat. Kelas *view* *kanban* menampilkan pengajuan per status tanpa kartu yang dapat diseret, sehingga status hanya berubah melalui *method* tersebut.

*Mixin* yang dipakai modul ini beserta model turunannya dirangkum pada Tabel 2.13. Tiga *mixin* pertama disediakan labfik\_core, sedangkan *mixin* pengajuan milik modul ini.

Tabel 2.13 *Mixin* dan Model Turunannya

| *Mixin* | Diwarisi oleh | Isi Bersama | Diisi Model Turunan |
| :---- | :---- | :---- | :---- |
| labfik.approval.mixin | Penetapan Jadwal | Status Draf sampai Dicabut, pengesah, berkas bertanda tangan, dan riwayat; action\_ajukan() dan action\_sahkan() | *Hook* pemeriksaan bahwa setiap kelas periode itu memiliki sesi, jumlah mahasiswa, dan dosen kelas (AB-PRK-05) |
| labfik.evidence.mixin | Pemeriksaan Kesiapan, Jurnal Sesi, Penilaian Kelas, dan Evaluasi Survei | Tanggal, pelapor, bukti, dan keterangan; tidak dapat dihapus; action\_koreksi() | *Hook* \_boleh\_dikoreksi(); jurnal hanya dikoreksi selama Draf |
| labfik.criteria.mixin | Survei Kepuasan (survey.survey) | kriteria\_tertinggi {compute} dan get\_kriteria(tanggal\_acuan) | \_cek\_k1() sampai \_cek\_k4() {abstract} |
| labfik.praktikum. pengajuan.mixin | Pemakaian Laboratorium dan Perubahan Sesi | Status, pengaju, pemutus, dan alasan; tidak dapat dihapus; action\_putuskan() dan action\_tarik() | *Hook* \_sebelum\_disetujui() dan \_efek\_disetujui() |

Selain pewarisan *mixin*, labfik.sesi, survey.survey, dan survey.question diperluas dengan \_inherit untuk menambah *field* hitung dan aspek survei. Versi modul hanya memakai mail.thread bawaan Odoo untuk mencatat perubahan; versi modul yang sudah terbit dan survei yang sudah ditetapkan tidak dapat diubah maupun dihapus. Mata kuliah, kelas, impor jadwal, pengaturan, dan status monev tidak memakai *mixin*.

#### **2.3.4.2.	Jadwal dan Sesi**

Model jadwal dan sesi ditunjukkan pada Gambar 2.15.

[gambar]

Gambar 2.15 *Design Class Diagram* Jadwal dan Sesi

Berdasarkan Gambar 2.15, Sesi di *addon* inti hanya menyimpan data yang dibutuhkan semua modul: kelas, pertemuan ke-, jenis pertemuan, moda, tanggal, jam, ruang, status, dan sesi asal. Modul ini memperluasnya dengan \_inherit untuk menambahkan *field* hitung, seperti is\_terpublikasi, is\_ditunda, is\_terlewat, dan melebihi\_kapasitas, serta *method* cari\_bentrok() yang dipakai bersama oleh impor jadwal, pemakaian laboratorium, dan perubahan sesi. Dengan cara ini *addon* inti tidak bergantung pada modul mana pun. Penetapan Jadwal mewarisi labfik.approval.mixin, sehingga pengajuan, pengunggahan berkas bertanda tangan, pengesahan, pencabutan, dan riwayatnya tidak ditulis ulang; modul ini cukup mengisi *hook* pemeriksaan bahwa setiap kelas periode itu memiliki sesi, jumlah mahasiswa, dan dosen kelas. Kelas *view* kalender dan *pivot* pada gambar ini melayani laporan jadwal (UC-PRK-10) dan laporan pelaksanaan (UC-PRK-16), sedangkan get\_jadwal\_terpadu() menggabungkan sesi luring dan pemakaian yang disetujui untuk laporan jadwal terpadu.

#### **2.3.4.3.	Versi Modul dan Kesiapan**

Model versi modul dan pemeriksaan kesiapan ditunjukkan pada Gambar 2.16.

[gambar]

Gambar 2.16 *Design Class Diagram* Versi Modul dan Kesiapan

Berdasarkan Gambar 2.16, *method* get\_berlaku() mengembalikan versi modul yang berlaku untuk satu mata kuliah pada tanggal tertentu dan dipakai oleh pemeriksaan kesiapan, jurnal, dan penilaian. Penerbit versi diperiksa melalui \_cek\_koordinator(), dan versi kedua dan seterusnya wajib memiliki catatan revisi. Pemeriksaan Kesiapan mewarisi labfik.evidence.mixin, sehingga tanggal, pelapor, bukti, dan larangan penghapusan diperoleh dari *mixin*. Kebutuhan bahan menyimpan nomor pertemuan, sehingga butir bahan dan pembagi PKG-17 hanya mencakup sesi yang benar-benar memakai bahan; keputusan boleh kosong selama penggantian bahan menunggu persetujuan. Butir pemeriksaan dirancang sebagai satu model dengan atribut kategori, bukan beberapa model terpisah per kategori, karena seluruh butir diisi pada satu formulir; isian per kategori dijaga validasi \_cek\_isian\_kategori().

#### **2.3.4.4.	Jurnal, Penilaian, dan Pengaturan**

Model jurnal sesi, penilaian kelas, dan pengaturan ditunjukkan pada Gambar 2.17.

[gambar]

Gambar 2.17 *Design Class Diagram* Jurnal, Penilaian, dan Pengaturan

Berdasarkan Gambar 2.17, Jurnal Sesi mewarisi labfik.evidence.mixin dan memiliki tabel anak presensi petugas, entri *log book*, dan riwayat. Jurnal berstatus draf, terkirim, atau diverifikasi. *Method* action\_kirim() memeriksa sesi dan kelengkapan isian, mencatat waktu kirim, dan langsung memverifikasi bila pengirimnya dosen kelas sesi itu. *Method* action\_verifikasi() hanya dapat dijalankan dosen kelas dan menjadi satu-satunya jalan bagi sesi untuk berstatus Terlaksana, sedangkan action\_kembalikan(alasan) mewajibkan alasan dan mengembalikan jurnal ke draf. Setiap pengiriman, verifikasi, dan pengembalian dicatat pada model log riwayat jurnal, sehingga pengembalian berulang tetap tertelusur. Presensi petugas dicocokkan dengan penugasan modul SDM untuk menandai petugas yang tidak sesuai. Penilaian Kelas menyimpan satu tautan LeADS per kelas, sedangkan rubriknya dibaca dari versi modul yang berlaku. Pengaturan modul dibuat sebagai satu rekaman yang dapat diubah KaLab, karena res.config.settings bawaan Odoo hanya dapat disimpan administrator sistem.

#### **2.3.4.5.	Survei dan Status Monev**

Model survei, evaluasi survei, dan status monev ditunjukkan pada Gambar 2.18.

[gambar]

Gambar 2.18 *Design Class Diagram* Survei dan Status Monev

Berdasarkan Gambar 2.18, survei memperluas survey.survey dan sekaligus mewarisi labfik.criteria.mixin. Dari *addon* survey diperoleh formulir publik dan penyimpanan jawaban; pembuatan respons dibatasi agar pengisian dari akun yang sedang masuk ditolak, karena Odoo mencatat identitas akun itu; dari *mixin* diperoleh *field* hitung kriteria\_tertinggi dan *method* get\_kriteria(), sedangkan survei cukup mengisi empat *method* abstrak \_cek\_k1() sampai \_cek\_k4() sesuai kriteria PKG-20. Ini contoh polimorfisme: *mixin* yang sama dipakai modul lain untuk indikator K1–K4 dengan isi pemeriksaan berbeda. Evaluasi Survei mewarisi labfik.evidence.mixin dengan tabel anak kesimpulan keenam aspek dan rencana tindak lanjut. Status Monev adalah formulir sementara (TransientModel) berisi pilihan periode dan tanggal acuan, yang menghitung persentase PKG-15 sampai PKG-19 hingga tanggal acuan dan membaca kriteria tertinggi PKG-20 per survei dari rekaman, lalu menerbitkan laporan bukti.

#### **2.3.4.6.	Keterlacakan ke Use Case dan Aturan Bisnis**

*Use case* yang mengubah status menjadi *method* publik pada model: Impor Jadwal Kelas menjadi action\_pratinjau() dan action\_impor(), Terbitkan Versi Modul menjadi action\_terbitkan(), Putuskan Pemakaian Lab dan Putuskan Perubahan Sesi menjadi action\_putuskan(), Tarik Pengajuan menjadi action\_tarik(), Setujui Substitusi Bahan menjadi action\_setujui\_substitusi(), Kirim Jurnal Sesi menjadi action\_kirim(), Verifikasi Jurnal Sesi menjadi action\_verifikasi() dan action\_kembalikan(alasan), Tetapkan Survei Kepuasan menjadi action\_tetapkan(), Batalkan Penetapan Survei menjadi action\_batalkan\_penetapan(), serta Nilai Efektivitas Tindak Lanjut menjadi action\_nilai\_efektivitas(nilai). *Use case* yang hanya mencatat data, seperti Ajukan Pemakaian Lab, Ajukan Perubahan Sesi, Catat Penilaian Kelas, dan Catat Evaluasi Survei yang status surveinya dihitung, dilayani fungsi create() bawaan beserta validasinya, sedangkan penyajian data dilayani read(), search\_read(), dan *method* get\_\*, misalnya get\_status() pada status monev. Tombol pada kelas *view* memanggil *method* tersebut, sehingga satu rangkaian dapat ditelusuri dari *use case* ke tombol, *method*, dan aturan bisnis.

Setiap aturan bisnis pada Tabel 2.11 diwujudkan dengan mekanisme Odoo: keunikan, seperti satu jurnal dan satu pemeriksaan per sesi, dengan \_sql\_constraints; aturan antar-*field*, seperti jam selesai setelah jam mulai, dengan @api.constrains; keadaan turunan, seperti sudah dipublikasikan, dengan *field* *compute*; persentase indikator dengan get_status(); urutan yang tidak boleh terlewat dengan *Template Method* dan *hook*; serta pembatasan data per kelas dengan *record rule* pada grup pengguna.

### **2.3.5.	Desain Antarmuka**

Desain antarmuka diturunkan dari *use case* dan *design class diagram*: setiap tampilan melayani *use case* tertentu, terikat pada satu model utama, dan tombolnya memanggil *method* pada subbab 2.3.4. Tampilan dibuat sebagai *wireframe* langsung pada Odoo 17 Community dengan *addon* tiruan yang diisi data fiktif, sehingga gambar pada subbab ini adalah rancangan antarmuka, bukan hasil implementasi modul. Seluruh teks antarmuka berbahasa Indonesia, sedangkan menu, pencarian, tombol aksi, dan baris status memakai komponen yang sudah disediakan Odoo. Sembilan tampilan disajikan, yaitu daftar kelas, enam kelas *view* inti, laporan jadwal terpadu, dan laporan status monev. Data fiktif pada tampilan disusun mengikuti aturan bisnis subbab 2.3.3, dengan laporan per tanggal acuan 24 September 2027\.

#### **2.3.5.1.	Daftar Kelas**

[gambar]

Gambar 2.19 Tampilan Daftar Kelas

Gambar 2.19 menunjukkan *list view* Kelas yang dipakai laboran untuk mengelola kelas praktikum per periode (UC-PRK-02). Setiap baris menampilkan mata kuliah, nama kelas, periode, jumlah mahasiswa, dosen koordinator, dan dosen kelas, sehingga pemeriksaan kapasitas ruang dan penerbitan modul memakai data yang sama. Pola list yang sama dipakai model lain yang hanya dikelola datanya, seperti mata kuliah.

#### **2.3.5.2.	Kanban Pemakaian Laboratorium**

[gambar]

Gambar 2.20 Tampilan *Kanban* Pemakaian Laboratorium

Gambar 2.20 menunjukkan kelas *view* pemakaian\_view\_kanban yang mengelompokkan pengajuan pemakaian laboratorium per status. Kartu memuat pemohon, ruang, waktu, dan jumlah peserta, serta penanda bila melebihi kapasitas atau ditolak karena bentrok dengan pemakaian lain yang lebih dahulu disetujui (UC-PRK-07 sampai 09).

#### **2.3.5.3.	Form Pemeriksaan Kesiapan**

[gambar]

Gambar 2.21 Tampilan *Form* Pemeriksaan Kesiapan

Gambar 2.21 menunjukkan kelas *view* kesiapan\_view\_form untuk pemeriksaan kesiapan satu sesi dengan butir per kategori, keputusan siap atau tunda, peringatan alat yang tidak tersedia dari data alat bersama, serta butir bahan untuk pertemuan itu. Karena penggantian satu bahan masih menunggu persetujuan dosen kelas, keputusan siap belum dapat ditetapkan (UC-PRK-11 dan 12, AB-PRK-15 dan 16).

#### **2.3.5.4.	Form Jurnal Sesi**

[gambar]

Gambar 2.22 Tampilan *Form* Jurnal Sesi

Gambar 2.22 menunjukkan kelas *view* jurnal\_view\_form untuk jurnal yang sudah terkirim, sehingga isiannya terkunci sampai dikembalikan. Baris status memuat Draf, Terkirim, dan Diverifikasi, sedangkan tombol Verifikasi dan Kembalikan hanya tersedia bagi dosen kelas. Tab Petugas, *Log Book*, Foto, dan Riwayat memuat rincian pelaksanaan (UC-PRK-13 dan 29).

#### **2.3.5.5.	Form Evaluasi Survei**

[gambar]

Gambar 2.23 Tampilan *Form* Evaluasi Survei

Gambar 2.23 menunjukkan kelas *view* evaluasi\_survei\_view\_form untuk evaluasi survei periode dengan kesimpulan keenam aspek dan rencana tindak lanjut yang memuat prioritas, penanggung jawab, tenggat, serta rerata sebelum dan sesudah untuk penilaian efektivitas. Tombol Nilai Efektivitas baru tampil setelah survei periode berikutnya dievaluasi (UC-PRK-23 dan 24, AB-PRK-30).

#### **2.3.5.6.	Kalender Sesi**

[gambar]

Gambar 2.24 Tampilan Kalender Sesi

Gambar 2.24 menunjukkan kelas *view* sesi\_view\_calendar yang menampilkan sesi yang sudah dipublikasikan dalam tampilan kalender bulanan, dengan warna per ruang dan panel penyaring kelas dan ruang. Tampilan ini menggantikan Gantt yang tidak tersedia di Odoo Community, sedangkan pemakaian laboratorium lain ditampilkan bersama sesi pada laporan jadwal terpadu (UC-PRK-10).

#### **2.3.5.7.	Pivot Laporan Pelaksanaan**

[gambar]

Gambar 2.25 Tampilan *Pivot* Laporan Pelaksanaan

Gambar 2.25 menunjukkan kelas *view* sesi\_view\_pivot yang merekap jumlah sesi per kelas menurut status Terjadwal, Terlaksana, dan Batal, sehingga KaLab dapat melihat keterlaksanaan setiap kelas sepanjang periode. Setiap kelas memiliki 16 pertemuan, dan sesi yang dipindah tercatat Batal beserta sesi penggantinya (UC-PRK-16).

#### **2.3.5.8.	Laporan Jadwal Terpadu**

[gambar]

Gambar 2.26 Tampilan Laporan Jadwal Terpadu

Gambar 2.26 menunjukkan laporan jadwal terpadu untuk satu minggu yang menggabungkan sesi praktikum yang sudah dipublikasikan dan pemakaian laboratorium yang disetujui dalam satu daftar, disertai rekaman konflik berupa pemakaian yang ditolak karena bentrok dan sesi yang dipindah beserta penggantinya. Laporan ini menjadi bukti jadwal terpadu dan rekaman konflik PKG-15 (UC-PRK-10).

#### **2.3.5.9.	Laporan Status Monev**

[gambar]

Gambar 2.27 Tampilan Laporan Status Monev

Gambar 2.27 adalah laporan status monev per periode. Setiap indikator ditampilkan dengan jenis skor, status, rincian unit yang belum memenuhi, jumlah sesi daring yang tidak dihitung, dan sumber datanya. PKG-16 memakai 12 sesi luring yang Terlaksana sebagai pembagi, sedangkan PKG-18 memakai 18 sesi rencana sampai tanggal acuan; PKG-20 ditampilkan per survei dan skor akhir ditetapkan penilai (UC-PRK-26).

## **2.4.	Rencana Pengujian**

Pengujian direncanakan dalam tiga bentuk dengan data fiktif: pengujian *black box* untuk memeriksa setiap fungsi berdasarkan masukan dan keluarannya tanpa melihat kode program (Wazlawick, 2024), pengujian kecocokan status monev untuk membandingkan angka indikator yang dihitung sistem dengan hitungan manual, dan *user acceptance testing* oleh calon pengguna. Pengujian belum dilaksanakan, sehingga seluruh tabel pada subbab ini merupakan rencana. Penelitian dinyatakan berhasil bila keempat kriteria pada Tabel 2.14 terpenuhi.

Tabel 2.14 Kriteria Keberhasilan Penelitian

| Kriteria | Ukuran Keberhasilan | Cara Pembuktian |
| :---- | :---- | :---- |
| Keterlacakan kriteria instrumen | Setiap kriteria pada Tabel 2.7 dan Tabel 2.12 memiliki kebutuhan pencatatan, kebutuhan pengecekan, dan rekaman yang diperiksa sistem | Pemeriksaan ulang kedua tabel tersebut terhadap modul yang dibangun setelah *sprint* keempat |
| Kebenaran fungsi dan aturan bisnis | Seluruh skenario pada Tabel 2.15 menghasilkan keluaran yang diharapkan, termasuk penolakan masukan yang melanggar aturan bisnis | Pengujian *black box* (subbab 2.4.1) |
| Kecocokan status monev | Seluruh angka status PKG-15 sampai PKG-20 yang dihitung sistem sama dengan hitungan manual pada setiap kondisi di Tabel 2.16 | Pengujian kecocokan status monev (subbab 2.4.2) |
| Penerimaan pengguna | Seluruh tugas setiap peran dapat diselesaikan tanpa kesalahan yang menghentikan proses, dan rata-rata skor *System Usability Scale* (SUS) sekurang-kurangnya 70 | *User acceptance testing* (subbab 2.4.3) |

### **2.4.1.	Pengujian Black Box**

Skenario *black box* diturunkan dari alur utama, varian, dan eksepsi *use case*, dan setiap skenario dikaitkan dengan aturan bisnis yang diujinya. Untuk aturan yang menolak masukan, sedikitnya satu masukan yang diterima dan satu yang ditolak diuji, sesuai teknik pembagian kelas ekuivalen atau *equivalence partitioning* (Wazlawick, 2024). Skenario juga mencakup perubahan status dan hak akses setiap grup pengguna. Skenario berhasil dinilai dari data atau status yang berubah sesuai rancangan, sedangkan skenario gagal melanggar satu aturan dan harus ditolak beserta sebabnya tanpa mengubah data. Tabel 2.15 meringkas skenario yang disusun untuk setiap *use case* kunci, kelompok aturan bisnis, perubahan status, dan hak akses, serta menguji setiap aturan minimal satu kali; hanya AB-PRK-22 dan AB-PRK-32 sampai AB-PRK-34 yang diuji pada subbab 2.4.2 karena menyangkut perhitungan. Saat pengujian dilaksanakan, tabel dilengkapi dengan data uji, hasil aktual, dan kesimpulan.

Tabel 2.15 Skenario Pengujian *Black Box*

| *Use Case* (Aktor) | Skenario Berhasil dan Hasil yang Diharapkan | Skenario Gagal (Aturan yang Diuji) |
| :---- | :---- | :---- |
| UC-PRK-03 Impor Jadwal Kelas (Laboran) | Mengimpor jadwal dua kelas dengan ruang yang cukup: 32 sesi Terjadwal, pertemuan 8 UTS dan pertemuan 16 UAS (AB-PRK-02). Mengimpor kelas 40 mahasiswa ke ruang berkapasitas 30: berhasil dengan peringatan dan sesi tidak memenuhi C3 (AB-PRK-03) | Ruang dan waktu beririsan: kelas yang bentrok tidak dibangkitkan (AB-PRK-01); penetapan jadwal sudah Diajukan: kelas terkunci (AB-PRK-04); jam atau ruang tidak valid: baris bermasalah ditampilkan |
| UC-PRK-04 Susun Penetapan Jadwal (Laboran) | Penetapan disahkan: seluruh sesi periode terbaca sudah dipublikasikan; dicabut: kembali belum dipublikasikan (AB-PRK-06) | Masih ada kelas tanpa sesi, jumlah mahasiswa, atau dosen kelas; sudah ada penetapan aktif (AB-PRK-05) |
| UC-PRK-05 Terbitkan Versi Modul (Dosen koordinator) | Menerbitkan versi 2: versi 2 berlaku dan versi 1 Diganti (AB-PRK-07) | Tanpa berkas dan tautan, nomor versi ganda, atau tanpa catatan revisi; mengubah versi yang sudah terbit (AB-PRK-08); bukan koordinator mata kuliah (AB-PRK-09) |
| UC-PRK-07 Ajukan Pemakaian Lab (Laboran) | Mencatat pemakaian pada ruang yang sesinya sudah menjadi daring: Diajukan (AB-PRK-01) | Waktu beririsan dengan sesi luring atau pemakaian yang Disetujui: yang bentrok ditampilkan (AB-PRK-01) |
| UC-PRK-08 Putuskan Pemakaian Lab (KaLab) | Menyetujui: pemakaian masuk jadwal terpadu | Menolak tanpa alasan; pemutus bukan KaLab (AB-PRK-10) |
| UC-PRK-09 Tarik Pengajuan (Petugas Praktikum) | Menarik pengajuan Diajukan: Ditarik | Menarik pengajuan yang sudah Disetujui (AB-PRK-11) |
| UC-PRK-11 Periksa Kesiapan Sesi (Laboran) | Butir perangkat lunak dibentuk dari versi modul dan butir bahan hanya muncul pada pertemuan yang mencantumkannya (AB-PRK-14). Semua butir baik sebelum jam mulai: siap dan memenuhi S1; diperiksa sesudah jam mulai: tersimpan tetapi tidak memenuhi S1 (AB-PRK-13) | Menetapkan siap padahal ada butir bermasalah (AB-PRK-15) atau penggantian bahan belum disetujui (AB-PRK-16); pemeriksaan kedua untuk sesi yang sama atau pemeriksaan sesi daring (AB-PRK-13) |
| UC-PRK-12 Setujui Substitusi Bahan (Dosen kelas) | Menyetujui: butir bahan dapat dinyatakan baik (AB-PRK-16) | Dosen yang tidak mengampu kelas itu (AB-PRK-16) |
| UC-PRK-13 Kirim Jurnal Sesi (Petugas Praktikum) | Asisten mengirim jurnal lengkap: Terkirim dan sesi tetap Terjadwal (AB-PRK-17). Dosen kelas mengirim: langsung Diverifikasi dan sesi Terlaksana (AB-PRK-35). Jurnal sesi daring tanpa presensi laboran: diterima (AB-PRK-19). Jurnal terlambat atau petugas di luar penugasan: hanya ditandai (AB-PRK-20, 21\) | Jam selesai sebelum jam mulai (AB-PRK-18); sesi luring tanpa presensi laboran, atau tanpa entri *log book* (AB-PRK-19); sesi Batal, belum dipublikasikan, atau sudah berjurnal (AB-PRK-17); sesi kelas lain (KNF-PRK-02) |
| UC-PRK-29 Verifikasi Jurnal Sesi (Dosen kelas) | Memverifikasi: sesi Terlaksana. Mengembalikan dengan alasan lalu dikirim ulang: tanpa jurnal baru dan riwayatnya tercatat (AB-PRK-17, 35\) | Dosen kelas lain memverifikasi; mengembalikan tanpa alasan (AB-PRK-35) |
| UC-PRK-14 Ajukan Perubahan Sesi (Petugas Praktikum) | Mengajukan pindah dengan usulan waktu dan ruang: Diajukan dan sesi terbaca ditunda | Pindah tanpa usulan pengganti; sesi sudah berjurnal atau Terlaksana (AB-PRK-12) |
| UC-PRK-15 Putuskan Perubahan Sesi (KaLab) | Menyetujui pindah: sesi asal Batal dan sesi pengganti Terjadwal; menyetujui daring: sesi tetap Terjadwal (AB-PRK-12). Menolak dengan alasan: sesi tidak lagi ditunda | Waktu pengganti bentrok (AB-PRK-01); menolak tanpa alasan (AB-PRK-10) |
| UC-PRK-17 Catat Penilaian Kelas (Dosen, Laboran) | Mencatat tautan LeADS beserta rekap 28 dari 30 praktikan: tersimpan | Tanpa tautan atau penilaian kedua (AB-PRK-23); rekap 35 praktikan untuk 30 mahasiswa (AB-PRK-36) |
| UC-PRK-20 dan 21 Tetapkan dan Batalkan Penetapan Survei (KaLab) | Menetapkan survei lengkap: Ditetapkan; membatalkan sebelum dibuka: Draf | Aspek tanpa butir atau tanpa target respons; mengubah target setelah ditetapkan (AB-PRK-26); membatalkan setelah dibuka (AB-PRK-27) |
| UC-PRK-22 Isi Survei Kepuasan (Responden) | Mengisi tanpa akun selama dibuka: respons tersimpan tanpa identitas (AB-PRK-28) | Mengisi sebelum dibuka atau sesudah ditutup; mengisi dari akun dosen yang sedang masuk (AB-PRK-28) |
| UC-PRK-23 Catat Evaluasi Survei (KaLab) | Evaluasi lengkap setelah ditutup: Dievaluasi dan kriteria tertinggi terbaca K3 | Sebelum ditutup atau tanpa respons, kesimpulan belum mencakup enam aspek, atau tindak lanjut tanpa penanggung jawab (AB-PRK-29) |
| UC-PRK-24 Nilai Efektivitas Tindak Lanjut (KaLab) | Menilai setelah survei berikutnya dievaluasi: Siklus Selesai | Survei periode berikutnya belum dievaluasi (AB-PRK-30) |
| Rekaman bukti dan hak akses (umum) | Mengoreksi jurnal melalui pengembalian: koreksi tersimpan beserta riwayatnya (AB-PRK-31) | Menghapus jurnal Diverifikasi (AB-PRK-31); asisten membuka menu status monev (KNF-PRK-02) |

### **2.4.2.	Pengujian Kecocokan Status Monev**

Pengujian ini membandingkan hasil sistem dengan hitungan manual penulis, yang menerapkan aturan perhitungan pada Tabel 2.11 dan Tabel 2.12 pada data uji yang sama. Data uji fiktif disusun untuk satu periode dengan dua kelas dari mata kuliah berbeda, yaitu kelas A berasisten dan kelas B tanpa asisten, masing-masing 16 sesi, dengan tanggal acuan akhir periode. Nilai awal pengaturan yang dipakai adalah ambang durasi 80% dari durasi rencana, batas pengiriman jurnal dua hari, dan sesi daring diizinkan. Setiap kondisi pada Tabel 2.16 hanya menyimpang pada hal yang disebutkan dari keadaan lengkap, sehingga penurunan status dapat dipastikan berasal dari cek yang dituju. Angka pada tabel adalah rancangan awal dan disesuaikan saat data uji dibuat. Pengujian lolos bila seluruh angka sistem sama dengan hitungan manual. Yang dibuktikan adalah kebenaran perhitungan; skor monev laboratorium tetap menjadi wewenang penilai.

Tabel 2.16 Skenario Pengujian Kecocokan Status Monev

| No | Indikator | Kondisi Data Uji | Hasil yang Diharapkan |
| :---- | :---- | :---- | :---- |
| 1\. | PKG-15 | 32 sesi pada jadwal yang disahkan sebelum sesi, tanpa bentrok, sesuai kapasitas, dan modulnya berlaku | 32 dari 32 sesi (100%) |
| 2\. | PKG-15 | Seperti nomor 1, tetapi kelas B berisi 40 mahasiswa di ruang berkapasitas 30 | 16 dari 32 sesi (50%); 16 sesi kelas B tercatat gagal C3 |
| 3\. | PKG-15 | Seperti nomor 1, tetapi penetapan jadwalnya dicabut | 0 dari 32 sesi (0%); seluruh sesi tercatat gagal C1 |
| 4\. | PKG-16 | 32 sesi terlaksana, satu di antaranya daring; seluruh sesi luring diperiksa sebelum jam mulai dengan semua butir baik | 31 dari 31 sesi luring (100%); 1 sesi daring disebutkan tidak dihitung |
| 5\. | PKG-16 | Seperti nomor 4, tetapi dua sesi diperiksa terlambat dan satu sesi tanpa pemeriksaan | 28 dari 31 sesi luring (90,3%); 3 sesi tercatat gagal S1, satu di antaranya juga S2–S4 |
| 6\. | PKG-17 | Tidak ada versi modul yang mencantumkan bahan | Dinyatakan tidak berlaku |
| 7\. | PKG-17 | Empat sesi luring terlaksana yang modulnya mencantumkan bahan; satu penggantian bahan belum disetujui dosen kelas | 3 dari 4 sesi (75%); 1 sesi tercatat gagal B3 |
| 8\. | PKG-18 | 32 sesi rencana; seluruh jurnal diverifikasi dan memenuhi C1–C5 | 32 dari 32 sesi (100%) |
| 9\. | PKG-18 | Seperti nomor 8, tetapi satu jurnal berdurasi di bawah ambang, satu jurnal belum diverifikasi, dan satu sesi daring saat pengaturan tidak mengizinkannya | 29 dari 32 sesi (90,6%); 3 sesi tercatat gagal C3, C1, dan C2 |
| 10\. | PKG-18 | Seperti nomor 8, tetapi satu sesi dipindah dan penggantinya terlaksana | 32 dari 32 sesi rencana (100%) |
| 11\. | PKG-19 | Kelas A memiliki tautan LeADS, rubrik, dan rekap 18 dari 20 praktikan lengkap; kelas B memiliki tautan tanpa rubrik dan tanpa rekap | 1 dari 2 kelas berbukti (50%); persentase indikatif praktikan lengkap 90% pada kelas berekap |
| 12\. | PKG-20 | Survei ditetapkan lengkap, memiliki respons, dan evaluasinya tercatat, tetapi tindak lanjutnya belum dinilai | Kriteria tertinggi K3 |
| 13\. | PKG-20 | Seperti nomor 12, ditambah survei periode berikutnya dievaluasi dan efektivitas tindak lanjut survei ini dinilai | Kriteria tertinggi K4 |

### **2.4.3.	User Acceptance Testing**

*User acceptance testing* dilakukan setelah kedua pengujian di atas selesai dan melibatkan perwakilan setiap aktor yang memiliki akun, yaitu KaLab, laboran, dosen, dan asisten, serta beberapa praktikan sebagai responden survei. Setiap peserta mengerjakan tugas sesuai perannya dengan data fiktif: laboran mengimpor jadwal dan memeriksa kesiapan sesi, asisten atau dosen mengirim jurnal sesi dan mengajukan perubahan, dosen memverifikasi jurnal dan menerbitkan versi modul, serta KaLab memutuskan pengajuan, menetapkan survei, dan membaca status monev. Peserta kemudian mengisi kuesioner SUS yang berisi sepuluh pernyataan berskala 1–5 dan menghasilkan skor 0–100 (Brooke, 1996). Pengujian diterima bila seluruh tugas dapat diselesaikan tanpa kesalahan yang menghentikan proses dan rata-rata skor SUS sekurang-kurangnya 70, yaitu batas bawah sistem yang layak menurut Bangor et al. (2008), sedangkan skor tersebut juga dibandingkan dengan penerapan Odoo sebelumnya di LabFIK, yaitu 81,88 (Anandar, 2026). Kesulitan pada setiap tugas dicatat dan dipakai sebagai bahan perbaikan sebelum modul diserahkan.

# **DAFTAR PUSTAKA**

Aditia, S., Miharja, M. N. D., & Aguswin, A. (2023). Implementasi sistem kehadiran praktikum berbasis QR-code dengan WhatsApp gateway menggunakan metode Rapid Application Development (RAD). *Jurnal Ilmiah Rekayasa dan Manajemen Sistem Informasi, 9*(2), 82–88. https\://ejournal.uin-suska.ac.id/index.php/RMSI/article/view/23693

Aji, H. S., Aji, A., & Restadianto, Z. (2024). Sistem informasi penjadwalan praktikum berbasis Android pada Laboratorium Geografi Fakultas Ilmu Sosial Universitas Negeri Semarang. *Indonesian Journal of Laboratory, 7*(2), 59–65. https\://doi.org/10.22146/ijl.v5i2.76651

Anandar, R. (2026). *Pengembangan modul perencanaan asisten praktikum berbasis Odoo OpenEduCat (Studi kasus: Laboratorium Fakultas Ilmu Komputer UPN "Veteran" Jakarta)* \[Skripsi, Universitas Pembangunan Nasional "Veteran" Jakarta\]. http\://repository.upnvj.ac.id/id/eprint/51635

Badan Standardisasi Nasional. (2018). *Persyaratan umum kompetensi laboratorium pengujian dan laboratorium kalibrasi (SNI ISO/IEC 17025:2017)*. Badan Standardisasi Nasional.

Bangor, A., Kortum, P. T., & Miller, J. T. (2008). An empirical evaluation of the System Usability Scale. *International Journal of Human–Computer Interaction, 24*(6), 574–594. https\://doi.org/10.1080/10447310802205776

Brooke, J. (1996). SUS: A "quick and dirty" usability scale. Dalam P. W. Jordan, B. Thomas, B. A. Weerdmeester, & I. L. McClelland (Ed.), *Usability evaluation in industry* (hlm. 189–194). Taylor & Francis.

Cahyaningrum, D., Sulistyawati, & Sari, H. T. M. (2024). Kepuasan pengguna laboratorium pendidikan. *Jurnal Pengelolaan Laboratorium Pendidikan, 6*(1), 17–23. https\://ejournal2.undip.ac.id/index.php/jplp/article/view/17350

Damanik, B., Alhaq, M. I., Ginting, R. U., & Situmorang, H. (2026). Sistem informasi pemakaian laboratorium komputer. *Jurnal Mahajana Informasi, 11*(1), 7–15. https\://doi.org/10.51544/jurnalmi.v11i1.6235

Gamma, E., Helm, R., Johnson, R., & Vlissides, J. (1994). *Design patterns: Elements of reusable object-oriented software*. Addison-Wesley.

Hidayati, A., Argianto, & Rini, B. P. (2025). Inovasi sistem penjadwalan laboratorium terpadu melalui aplikasi M-Room berbasis Google Spreadsheet di Poltekkes Kemenkes Jakarta I. *Jurnal Pengelolaan Laboratorium Pendidikan, 7*(2), 139–150. https\://ejournal2.undip.ac.id/index.php/jplp/article/view/27113

International Organization for Standardization. (2011). *Systems and software engineering — Systems and software quality requirements and evaluation (SQuaRE) — System and software quality models* (ISO/IEC Standard No. 25010:2011). ISO.

Iswanto, D., & Mulyono, H. B. (2021). Analisis manajemen laboratorium terpadu mikroskopis di Fakultas Kedokteran Universitas Cenderawasih Jayapura Papua (Studi kasus). *Indonesian Journal of Laboratory, 4*(1), 21–29. https\://journal.ugm.ac.id/ijl/article/view/65346

Kementerian Pendidikan Tinggi, Sains, dan Teknologi. (2025). *Peraturan Menteri Pendidikan Tinggi, Sains, dan Teknologi Nomor 39 Tahun 2025 tentang Penjaminan Mutu Pendidikan Tinggi*.

Khair, A., Ulya, D. I., & Amrozi, Y. (2022). A problem of information system integration at a university in Indonesia. *SAINTEKBU, 14*(2), 9–15. https\://ejournal.unwaha.ac.id/saintek/article/view/838

Nurrohmah, W. M., & Wiratama, J. (2022). Enterprise Resource Planning (ERP) SAP Business One evaluation and improvement recommendation using customized Odoo. *Ultima InfoSys: Jurnal Ilmu Sistem Informasi, 13*(2), 77–84. https\://doi.org/10.31937/si.v13i2.2802

Setyoko, A., Raharjo, T., & Fitriani, A. N. (2024). Effectivity improvement of hybrid project management Water-Scrum-Fall with Six Sigma implementation. *JITK (Jurnal Ilmu Pengetahuan dan Teknologi Komputer), 10*(1), 124–131. https\://doi.org/10.33480/jitk.v10i1.5539

Universitas Pembangunan Nasional "Veteran" Jakarta. (2026). *Instrumen monev laboratorium UPNVJ 2026 (Versi 1.1)* \[Dokumen tidak dipublikasikan\].

Warsono, & Mulyono, H. (2022). Sistem informasi manajemen penjadwalan penggunaan laboratorium pada Poltekkes Kemenkes Jambi. *Jurnal Manajemen Sistem Informasi, 7*(1), 40–50. https\://ejournal.unama.ac.id/index.php/jurnalmsi/article/view/1077

Wazlawick, R. S. (2024). *Object-oriented analysis and design for information systems: Modeling with BPMN, OCL, IFML, and Python* (2nd ed.). Morgan Kaufmann.

Wijaya, G. F., Oktadini, N. R., Sevtiyuni, P. E., & Buchari, M. A. (2022). Adoption of SNI ISO/IEC 17025:2017 principles for laboratory management information system development. *Ultima InfoSys: Jurnal Ilmu Sistem Informasi, 13*(1), 37–45. https\://doi.org/10.31937/si.v13i1.2678

# **LAMPIRAN**

## **Lampiran 1: Daftar Pertanyaan dan Jawaban Tertulis Wawancara Kepala Laboratorium**

Narasumber wawancara adalah Kepala Laboratorium FIK UPN "Veteran" Jakarta. Daftar pertanyaan diserahkan saat pertemuan dengan narasumber pada 5 November 2026, dijawab secara tertulis melalui Google Sheets atas permintaan narasumber, dan diterima pada 19 November 2026. Jawaban dimuat sebagaimana diterima, tanpa penyuntingan. Lampiran ini memuat bagian umum (U1–U10) dan bagian pelaksanaan praktikum (P1–P19); bagian modul lain tidak disertakan. Jawaban yang berisi alur, kontrol, pembagian peran, maupun rekomendasi sistem adalah usulan tata kelola, bukan pernyataan bahwa praktik tersebut sudah berjalan.

| Pertanyaan | Jawaban |
| :---- | :---- |
| **A. Pertanyaan Umum** |  |
| U1. Layanan apa saja yang diberikan FIKLAB, dan di ruang mana saja? | FIKLAB memberikan layanan pendukung pendidikan, penelitian, dan kegiatan akademik melalui ruang sekretariat laboratorium serta laboratorium bidang. Situs resmi FIK mencantumkan Sekretariat Laboratorium di Gedung Ki Hadjar Dewantara Lantai 3 dan 8 laboratorium bidang: Immersive dan Multimedia, Cybersecurity dan Networking, Big Data dan Data Science, Artificial Intelligence dan Robotics, Enterprise System, E-Governance, Internet of Things, serta Software Engineering. Layanan yang dipublikasikan mencakup peminjaman ruang, penggunaan sarana, peminjaman 3D printer, permintaan perangkat lunak, pendaftaran dan pelaksanaan asisten praktikum, survei layanan, serta informasi jadwal laboratorium. Detail ruang fisik, nomor ruang, kapasitas, dan pembagian pengelola perlu dicocokkan dengan data inventaris/denah terbaru. |
| U2. Di struktur FIK, lab berada di bawah siapa dan melapor ke siapa? | Secara operasional, Kepala Laboratorium mengoordinasikan layanan dan kegiatan laboratorium serta melakukan koordinasi dengan pimpinan fakultas dan unit terkait. Garis komando formal, pejabat yang menjadi atasan langsung, dan mekanisme pelaporan periodik perlu mengikuti SK/struktur organisasi FIK yang berlaku. |
| U3. Peran apa saja yang terlibat di lab, dan berapa orang tiap peran? | Peran yang diperlukan dalam pengelolaan meliputi Kepala Laboratorium, laboran/teknisi, dosen pengampu atau koordinator praktikum, asisten/mentor praktikum, serta unit pendukung fakultas seperti pengelola BMN/sarpras dan TIK. Jumlah personel aktif per peran, penempatan per ruang, serta status penugasannya harus diisi berdasarkan SK, daftar pegawai, dan daftar asisten semester berjalan. |
| U4. Keputusan apa yang Bapak ambil sendiri sebagai KaLab, dan keputusan apa yang harus naik ke Kaprodi, Wadek, atau Dekan? | Kepala Laboratorium dapat mengoordinasikan operasional harian, penjadwalan penggunaan ruang sesuai kewenangan, pemeriksaan kesiapan fasilitas, penanganan awal gangguan, pembagian tugas teknis, dan penyampaian usulan kebutuhan. Keputusan yang berdampak pada anggaran, pengadaan, perubahan aset/BMN, kebijakan fakultas, penetapan personel formal, atau penggunaan sumber daya lintas unit perlu diajukan kepada pejabat berwenang sesuai delegasi dan aturan universitas. Batas kewenangan final harus merujuk pada SK dan ketentuan internal. |
| U5. Bagaimana siklus waktu kegiatan lab dalam setahun? Seperti kapan semester mulai, kapan jadwal praktikum disusun, kapan anggaran diajukan, hingga audit biasanya | Siklus kegiatan mengikuti kalender akademik. Menjelang semester, prodi/dosen menyampaikan kebutuhan praktikum dan jadwal; laboratorium mengoordinasikan ruang, perangkat, software, modul, dan asisten. Selama semester dilakukan layanan praktikum, peminjaman ruang/peralatan, pencatatan penggunaan, dan penanganan gangguan. Pada akhir semester dilakukan rekap pelaksanaan, evaluasi layanan, inventarisasi kebutuhan perbaikan, serta penyusunan usulan untuk periode berikutnya. Pengajuan anggaran dan jadwal audit mengikuti kalender perencanaan serta kebijakan fakultas/universitas; tanggal pastinya perlu disesuaikan dengan kalender resmi. |
| U6. Saat ini data dan dokumen lab disimpan di mana? Misalnya jadwal, presensi, nilai, inventaris, aturan, surat, dan laporan | Dokumen dan data yang perlu dikelola meliputi jadwal laboratorium, formulir peminjaman ruang, formulir peminjaman 3D printer, lembar penggunaan sarana, permintaan software, pendaftaran asisten, pelaksanaan dan survei asisten, survei layanan, data inventaris, SOP/IK, surat, berita acara, serta laporan kegiatan. Situs FIK telah menyediakan sejumlah formulir dan informasi layanan laboratorium secara daring. Lokasi penyimpanan arsip kerja internal (drive, email, SIMPEL, arsip fisik, atau aplikasi lain), pengelola folder, dan aturan akses perlu dipetakan lebih lanjut. |
| U7. Sistem apa saja yang digunakan FIKLAB sekarang, dan data apa yang ada di masing-masing? | Sumber publik menunjukkan adanya layanan/formulir laboratorium pada situs FIK, termasuk peminjaman ruang, 3D printer, penggunaan sarana, permintaan software, pendaftaran dan pelaksanaan asisten, survei asisten, survei layanan, serta jadwal laboratorium. Sistem lain yang digunakan untuk akademik atau administrasi, misalnya SIAKAD, SIMPEL, LeADS, penyimpanan cloud, dan sistem BMN, perlu diinventarisasi bersama operator masing-masing. Perlu dibuat matriks nama sistem, pemilik data, jenis data, frekuensi pembaruan, dan integrasi yang dimungkinkan. |
| U8. Bisakah bapak ceritakan audit terakhir yang dijalankan FIKLAB seperti kapan, apa yang disajikan, serta bagaimana bukti dikumpulkan? serta aspek mana yang paling sulit dibuktikan, dan kenapa? | Audit atau monev perlu disiapkan dengan bukti yang dapat ditelusuri: dokumen kebijakan, SK, SOP/IK, jadwal, daftar hadir, berita acara, laporan asisten, inventaris, bukti pemeliharaan, dokumentasi kegiatan, survei, dan tindak lanjut temuan. Informasi mengenai audit terakhir, tanggal, auditor, ruang lingkup, dan temuan aktual harus diisi berdasarkan laporan audit/AMI atau notulen resmi. Area yang berpotensi sulit dibuktikan adalah konsistensi pencatatan lintas ruang, histori pemeliharaan, kompetensi dan penugasan personel, serta tindak lanjut keluhan apabila bukti masih tersebar. |
| U9. Di luar monev, apa manfaat yang Bapak harapkan dari sistem lab ini? | Selain monev, sistem diharapkan menjadi pusat informasi operasional laboratorium: layanan dan peminjaman ruang, jadwal, kesiapan perangkat, inventaris dan lokasi aset, pemeliharaan, pengelolaan software/lisensi, penugasan dan kompetensi asisten/laboran, dokumentasi praktikum, pengaduan, serta pelaporan. Sistem juga diharapkan mengurangi pencatatan berulang, menyediakan jejak audit, mempercepat pencarian dokumen, dan menghasilkan dashboard untuk pengambilan keputusan. |
| U10. Apakah saat ini ada tenaga yang realistis punya waktu untuk mencatat kegiatan lab secara rutin? | Pencatatan rutin idealnya dilakukan oleh petugas yang memang menjalankan proses, bukan dibebankan seluruhnya kepada Kepala Laboratorium. Laboran/teknisi dapat mencatat kesiapan ruang, inventaris, dan pemeliharaan; asisten/dosen mencatat pelaksanaan sesi; admin/sekretariat mengelola dokumen dan rekap; Kepala Laboratorium memverifikasi. Ketersediaan waktu dan pembagian beban kerja personel yang ada perlu dikonfirmasi. Sistem harus sederhana, berbasis formulir, dan menghindari input data ganda. |
| **B. Pelaksanaan Praktikum** |  |
| P1. Untuk pelaksanaan praktikum, mulai dari persiapan sampai evaluasi, apa yang Bapak anggap sebagai tanda praktikum dalam satu semester berjalan baik? Apakah ada target atau angka yang dipantau, walaupun tidak tertulis? Risiko apa yang paling sering terjadi? | Praktikum yang baik ditandai oleh jadwal dan modul yang tersedia, ruang/perangkat/software siap, petugas kompeten, sesi terlaksana sesuai durasi, presensi dan aktivitas tercatat, capaian pembelajaran dapat dievaluasi, serta gangguan ditangani. Indikator dapat meliputi persentase sesi terlaksana, kesiapan perangkat sebelum sesi, jumlah gangguan dan waktu penyelesaian, kelengkapan laporan, serta kepuasan pengguna. Risiko utama antara lain perangkat/jaringan gagal, software/lisensi bermasalah, jadwal bentrok, petugas tidak hadir, dan kehilangan/kerusakan data atau alat. |
| P2. Bagaimana jadwal praktikum tiap semester disusun sampai digunakan di lab? a. Dari mana sumber jadwalnya, misalnya SIAKAD, prodi, atau BAAK? b. Kapan jadwal diterima atau ditetapkan, dan siapa yang membagi kelas ke ruang lab? c. Di mana dan bagaimana jadwal diumumkan ke dosen, asisten, laboran, dan mahasiswa? | Jadwal bersumber dari jadwal akademik/prodi dan kebutuhan dosen pengampu. Setelah jadwal diterima, laboratorium memetakan kelas ke ruang berdasarkan kapasitas, spesifikasi perangkat, software, dan ketersediaan waktu; konflik diklarifikasi dengan prodi/dosen dan dicatat. Jadwal final diumumkan melalui kanal resmi dan disampaikan kepada dosen, asisten, laboran, serta pengguna. Situs FIK telah menyediakan informasi jadwal laboratorium; sumber data utama dan pejabat yang mengesahkan jadwal perlu dikonfirmasi. |
| P3. Bagaimana pemakaian lab di luar praktikum, seperti ujian, seminar, riset, atau peminjaman ruang, diajukan, disetujui, dan dicatat? Kalau jadwal bentrok, siapa yang memutuskan? Bisa diceritakan kejadian bentrok terakhir? | Penggunaan di luar praktikum sebaiknya diajukan melalui formulir peminjaman ruang dengan mencantumkan pemohon, tujuan, tanggal/waktu, jumlah peserta, ruang, dan kebutuhan fasilitas. Situs layanan FIK mempublikasikan formulir peminjaman ruang laboratorium. Permohonan diperiksa terhadap jadwal dan kapasitas; jika tersedia, petugas berkoordinasi mengenai perlengkapan, sedangkan jika tidak tersedia pemohon mengajukan alternatif. Keputusan konflik mengikuti pejabat/pengelola ruang yang ditetapkan. Kejadian bentrok terakhir perlu diisi dari catatan aktual. |
| P4. Bagaimana modul praktikum disiapkan saat ini? a. Siapa yang menyusun dan memperbarui modul, dan apakah ada pengesahan atau penanda versi? b. Kapan modul harus siap, dan bagaimana dibagikan ke asisten dan mahasiswa? c. Pernahkah modul yang dipegang dosen berbeda dengan yang dipegang asisten? | Modul disusun oleh dosen pengampu/koordinator mata kuliah dengan dukungan laboratorium bila terkait perangkat dan prosedur teknis. Modul perlu memuat tujuan/CPMK, langkah kerja, kebutuhan software/alat, aturan keselamatan, dan penilaian. Setiap modul diberi identitas mata kuliah, versi, tanggal, dan pihak yang menyetujui. Modul dibagikan melalui repositori resmi atau LMS sebelum praktikum. Konsistensi versi perlu dijaga dengan satu sumber dokumen terkendali. |
| P5. Instrumen meminta setiap sesi praktikum punya jadwal sah tanpa konflik, serta modul versi berlaku yang bisa diakses sebelum sesi dimulai. Menurut Bapak, siapa yang sebaiknya menetapkan jadwal dan mengesahkan modul, dan paling lambat kapan modul harus tersedia: awal semester atau beberapa hari sebelum sesi? | Jadwal sebaiknya ditetapkan melalui koordinasi prodi dan laboratorium sesuai kewenangan akademik. Modul disahkan oleh dosen/koordinator mata kuliah atau pejabat akademik yang ditentukan. Modul final idealnya tersedia sebelum semester dimulai agar asisten dan laboran dapat menyiapkan perangkat; perubahan mendadak harus memiliki catatan revisi dan pemberitahuan. Penetapan pejabat pengesah perlu mengikuti aturan prodi/fakultas. |
| P6. Sebelum semester dan sebelum sesi dimulai, bagaimana kesiapan PC, software, jaringan, listrik, dan proyektor dipastikan? Siapa yang mengecek, kapan, dan apakah hasilnya dicatat? Bagaimana permintaan software dari dosen diterima dan diinstal, dan bagaimana lisensinya dikelola? | Kesiapan perlu diperiksa sebelum semester dan diverifikasi kembali sebelum sesi atau kelompok sesi dimulai. Checklist mencakup jumlah PC berfungsi, sistem operasi, software dan versi, lisensi, jaringan/internet, listrik, proyektor, periferal, akun, serta perangkat khusus. Laboran/teknisi mengisi checklist; dosen/asisten melaporkan kebutuhan khusus; Kepala Laboratorium atau petugas yang ditunjuk menetapkan status siap. Permintaan software sebaiknya diajukan melalui formulir resmi, diperiksa kompatibilitas dan lisensinya, lalu diinstal oleh petugas berwenang. |
| P7. Kalau saat sesi ada PC yang mati atau software yang belum terpasang, apa yang dilakukan? Siapa yang memutuskan sesi tetap jalan, ditunda, atau pindah ruang? Apakah kejadian itu dilaporkan, dan bagaimana tindak lanjutnya agar tidak terulang? | Gangguan dilaporkan kepada laboran/teknisi dan dicatat dalam tiket/log insiden berisi ruang, perangkat, waktu, gejala, dampak, dan tindakan. Petugas melakukan troubleshooting atau menyediakan perangkat pengganti. Keputusan sesi tetap berjalan, pindah ruang, dialihkan, atau ditunda dilakukan bersama dosen pengampu dan pengelola laboratorium sesuai dampak gangguan. Setelah itu dilakukan perbaikan, verifikasi, dan analisis penyebab agar masalah tidak berulang. |
| P8. Instrumen meminta seluruh alat, software, dan utilitas dinyatakan siap sebelum sesi, lengkap dengan checklist dan keputusan siap atau tunda. Menurut Bapak, pengecekan sebaiknya dilakukan per sesi, per hari, atau per awal semester? Siapa yang mengisi checklist, dan siapa yang berhak menyatakan sesi ditunda? | Checklist singkat sebaiknya dilakukan sebelum setiap sesi untuk perangkat yang digunakan, didukung pemeriksaan menyeluruh per hari atau berkala untuk kondisi ruang dan jaringan. Laboran/teknisi atau petugas yang ditunjuk mengisi; dosen/asisten mengonfirmasi kebutuhan praktikum; Kepala Laboratorium/koordinator yang diberi kewenangan menetapkan status siap atau tunda. Sistem perlu menyimpan waktu pemeriksaan, petugas, hasil, temuan, dan tindak lanjut. |
| P9. Apakah ada praktikum di FIK yang memakai bahan fisik, misalnya komponen IoT atau elektronik, filamen 3D printer, atau bahan habis pakai lain? Kalau ada, bagaimana kebutuhan per sesi ditentukan, stok dicek, dan siapa yang menyiapkan? Kalau tidak ada, apakah Bapak setuju indikator bahan praktikum dinyatakan tidak berlaku untuk FIKLAB? | Kegiatan tertentu dapat menggunakan bahan/perangkat fisik seperti sensor, mikrokontroler, modul komunikasi, komponen elektronik, filamen 3D printer, kabel, dan bahan habis pakai. Jenis dan jumlah aktual harus dipastikan per mata kuliah/praktikum. Kebutuhan dihitung berdasarkan modul, jumlah kelompok, dan cadangan wajar; stok diperiksa sebelum sesi; laboran menyiapkan dan mencatat pengeluaran/pengembalian. Jika suatu praktikum tidak menggunakan bahan habis pakai, indikator dapat dinyatakan tidak relevan untuk sesi tersebut dengan alasan. |
| P10. Bagaimana pelaksanaan sesi praktikum terekam saat ini? a. Catatan apa saja yang dihasilkan, misalnya form asistensi, presensi di SIAKAD atau SIMPEL, berita acara, atau foto? b. Siapa yang mengisi, dan kapan diisi? c. Untuk kelas yang tidak didampingi asisten, pelaksanaannya terekam di mana? | Rekaman sesi idealnya mencakup jadwal, mata kuliah/kelas, ruang, modul/versi, dosen, asisten, laboran, presensi praktikan, waktu mulai-selesai, materi/aktivitas, kondisi fasilitas, insiden, dan catatan tindak lanjut. Pengisian dilakukan oleh asisten atau dosen yang memimpin sesi, dengan verifikasi laboran bila diperlukan. Untuk kelas tanpa asisten, dosen atau petugas yang ditunjuk tetap mengisi catatan sesi. Form asistensi dan presensi yang sudah digunakan dapat menjadi sumber awal, setelah dipetakan sistem penyimpanannya. |
| P11. Laporan form asistensi yang masuk sekarang diperiksa oleh siapa, kapan, dan apa yang dicek? Selain untuk honor, laporan itu dipakai untuk apa? Bagaimana jika ada laporan ganda atau isinya tidak sesuai? | Laporan diperiksa oleh dosen pengampu/koordinator dan/atau petugas laboratorium yang ditunjuk. Pemeriksaan meliputi kesesuaian jadwal, identitas kelas/petugas, presensi, waktu, aktivitas, kelengkapan bukti, dan catatan kendala. Selain dasar administrasi honor bila berlaku, laporan digunakan untuk memantau keterlaksanaan, beban kerja, kualitas pendampingan, dan tindak lanjut masalah. Laporan ganda atau tidak sesuai dikembalikan untuk klarifikasi dan diberi status revisi, bukan langsung dihapus. |
| P12. Kalau sesi batal, pindah waktu atau ruang, dialihkan online, atau diganti, bagaimana prosedurnya? Siapa yang menyetujui, dicatat di mana, dan bagaimana memastikan sesi pengganti benar-benar terlaksana? Bisa diceritakan kejadian terakhir? | Perubahan sesi harus diajukan oleh dosen/pihak pemohon dan disetujui oleh pihak yang berwenang sesuai aturan akademik dan pengelolaan ruang. Perubahan dicatat pada jadwal resmi beserta alasan, jadwal/ruang pengganti, pihak yang menyetujui, dan pemberitahuan kepada praktikan serta petugas. Sesi pengganti ditutup dengan presensi dan berita acara/catatan pelaksanaan. Bukti kejadian terakhir perlu diambil dari jadwal dan komunikasi resmi. |
| P13. Instrumen menghitung sesi memenuhi jika terlaksana sesuai jadwal, modul, dan durasi, dengan presensi praktikan, asisten, laboran, dan dosen, serta perubahan yang disahkan. Menurut Bapak, siapa yang sebaiknya mengisi catatan sesi: asisten, dosen, atau laboran? Apakah form asistensi boleh digantikan sistem, atau harus tetap berjalan untuk keperluan honor? Apakah presensi cukup ditautkan dari SIAKAD atau SIMPEL? | Catatan sesi paling realistis diisi oleh asisten atau dosen yang hadir karena mengetahui pelaksanaan secara langsung; laboran melengkapi aspek kesiapan fasilitas dan gangguan. Dosen pengampu memverifikasi substansi, sedangkan Kepala Laboratorium memantau rekap. Form asistensi dapat diintegrasikan atau digantikan oleh formulir digital apabila seluruh elemen bukti tetap tercakup dan disetujui unit yang berwenang. |
| P14. Bagaimana praktikan dinilai saat ini? a. Komponen nilai apa saja yang dipakai, dan apakah ada rubrik yang mengacu ke CPMK? b. Siapa yang menilai, dosen atau asisten, dan bagaimana penilaian disamakan jika penilainya lebih dari satu? c. Nilai per tugas dan nilai akhir dicatat di mana: SIAKAD, LeADS, atau spreadsheet dosen? d. Bagaimana nilai individu dibedakan dari nilai kelompok, dan apakah ada remediasi? | Penilaian mengikuti RPS dan CPMK mata kuliah. Komponen dapat mencakup persiapan, proses/partisipasi, hasil praktik, laporan, kuis, dan ujian praktik sesuai karakter mata kuliah. Dosen bertanggung jawab atas penilaian akhir; asisten dapat membantu menilai dengan rubrik yang ditetapkan dosen. Kalibrasi dilakukan melalui rubrik, contoh hasil, dan moderasi. Nilai resmi tetap dicatat pada sistem akademik/LMS yang ditetapkan; sistem laboratorium cukup menyimpan bukti pendukung dan tautan/rekap sesuai kewenangan. |
| P15. Instrumen meminta penilaian individual yang bisa ditelusuri ke rubrik, sedangkan nilai tersimpan di SIAKAD. Menurut Bapak, bukti apa yang realistis disimpan sistem lab: lampiran rubrik dan rekap per kelas dari dosen, tautan ke LeADS atau SIAKAD, atau ekspor nilai? Siapa yang mengunggah, dan kapan? | Bukti yang realistis disimpan sistem laboratorium adalah versi modul, rubrik penilaian, berita acara praktikum, rekap kelengkapan penilaian per kelas, dan tautan ke LMS/SIAKAD. Nilai individu sebaiknya tidak disalin bila tidak diperlukan dan aksesnya harus dibatasi. Dosen pengampu atau petugas yang diberi mandat mengunggah bukti setelah sesi/akhir periode penilaian; Kepala Laboratorium memeriksa kelengkapan administratif. |
| P16. Apakah lab pernah mengukur kepuasan pengguna, baik mahasiswa, dosen, maupun asisten? Kalau pernah, instrumennya apa, kapan dilakukan, berapa responden, dan hasilnya dipakai untuk apa? Keluhan tentang lab sekarang masuk lewat mana, dan siapa yang menanganinya? | Situs FIK menyediakan formulir Survei Layanan Laboratorium dan survei pelaksanaan asisten, yang dapat menjadi instrumen awal. Frekuensi, jumlah responden, hasil survei, dan tindak lanjut aktual perlu diperiksa pada rekap survei. Keluhan sebaiknya diterima melalui kanal/formulir resmi, diberi nomor tiket, diklasifikasikan (fasilitas, jaringan, software, layanan, keselamatan), ditugaskan kepada PIC, dan ditutup setelah pelapor atau penanggung jawab memverifikasi penyelesaian. |
| P17. Instrumen meminta survei kepuasan dengan instrumen dan target respons yang ditetapkan sebelumnya, mencakup alat, bahan, layanan, keselamatan, akses, dan pengalaman belajar, lalu ada rencana tindak lanjut yang dibandingkan pada periode berikutnya. Menurut Bapak, survei sebaiknya dilakukan kapan, siapa respondennya, apakah perlu digabung dengan survei fakultas atau EDOM, dan siapa yang menindaklanjuti hasilnya? | Survei dapat dilakukan pada akhir semester setelah pengguna memperoleh pengalaman layanan, dan/atau setelah kegiatan peminjaman khusus. Responden meliputi mahasiswa, dosen, asisten, dan pengguna ruang. Instrumen mencakup ketersediaan dan kondisi alat, software/jaringan, bahan, layanan petugas, keselamatan, aksesibilitas, serta pengalaman belajar. Survei dapat diselaraskan dengan survei fakultas/EDOM untuk menghindari duplikasi, tetapi pertanyaan khusus laboratorium tetap perlu tersedia. Hasil dianalisis per ruang/layanan dan ditindaklanjuti dengan PIC serta tenggat. |
| P18. Apa kendala terbesar yang dihadapi saat ini dalam: a. menyiapkan praktikum (jadwal, modul, kesiapan PC dan software)? b. menjalankan dan merekam sesi praktikum? c. mengevaluasi praktikum (penilaian dan kepuasan pengguna), termasuk saat bukti diminta untuk monev? | Kendala yang perlu diidentifikasi: (a) persiapan—data jadwal dan kebutuhan software/perangkat datang dari beberapa pihak, waktu instalasi terbatas, dan kondisi PC/jaringan tidak seragam; (b) pelaksanaan—gangguan teknis, perubahan jadwal, ketidakhadiran petugas, serta pencatatan yang tersebar; (c) evaluasi—bukti tidak terkumpul dalam satu repositori, format laporan berbeda, data kepuasan belum selalu terhubung dengan tindak lanjut, dan akses nilai mahasiswa harus dijaga. Daftar kendala aktual perlu divalidasi melalui pengalaman semester berjalan. |
| P19. Jika pelaksanaan praktikum nanti tercatat dalam satu sistem, siapa saja yang boleh mengisi, menyetujui, dan melihat datanya? Rekap atau laporan apa yang paling Bapak butuhkan, misalnya daftar sesi yang tidak terlaksana, rekap kesiapan per ruang, atau rekap kepuasan per semester, dan mana yang paling mendesak? | Hak akses sebaiknya berbasis peran: dosen mengelola jadwal/modul dan memverifikasi sesi mata kuliahnya; asisten mengisi presensi/catatan sesi sesuai penugasan; laboran mengisi checklist, inventaris, dan insiden teknis; admin mengelola formulir dan arsip; Kepala Laboratorium memantau serta menyetujui sesuai kewenangan; pimpinan dan auditor melihat laporan sesuai kebutuhan. Laporan prioritas: jadwal dan sesi terlaksana/tidak terlaksana, kesiapan ruang/perangkat, insiden dan waktu penyelesaian, penugasan petugas, serta rekap kepuasan per semester. |

## **Lampiran 2: Daftar Kebutuhan Fungsional**

Setiap kebutuhan diberi jenis *evident* (E) atau *hidden* (H) dan lapis Inti atau Pelengkap. Nomor KF-PRK-50 tidak dipakai karena kebutuhan impor nilai dihapus.

| Kode | Kebutuhan Fungsional | Aktor | Kriteria/Bukti Instrumen |
| :---- | :---- | :---- | :---- |
| **A. Jadwal dan Sesi (PKG-15)** |  |  |  |
| KF-PRK-01 (E, Inti) | Laboran mengelola mata kuliah (kode unik, nama, prodi, semester) dan kelas per periode (nama, jumlah mahasiswa, dosen koordinator, dosen kelas) | Laboran | PKG-15 C3, pembagi 15–19 |
| KF-PRK-02 (E, Pelengkap) | Laboran mengimpor mata kuliah dan kelas dari berkas alokasi per periode dengan kode mata kuliah sebagai kunci | Laboran | Mempercepat KF-PRK-01 |
| KF-PRK-03 (E, Inti) | Laboran mengimpor berkas jadwal kelas (kode mata kuliah, kelas, hari, jam, ruang, dosen, jumlah mahasiswa) setelah kolom ruang dilengkapi sesuai pemetaan laboratorium; sistem membangkitkan sesi bertanggal untuk seluruh pertemuan periode | Laboran | PKG-15 pembagi, PKG-18 pembagi |
| KF-PRK-04 (H, Inti) | Sistem menolak sesi atau pemakaian laboratorium yang tumpang tindih ruang dan waktu dengan sesi atau pemakaian yang disetujui, dan menyebutkan bentroknya | Sistem | PKG-15 C2 |
| KF-PRK-05 (H, Inti) | Sistem memperingatkan bila jumlah mahasiswa kelas melebihi kapasitas ruang dan menandai sesi itu tidak memenuhi C3 | Sistem | PKG-15 C3 |
| KF-PRK-06 (E, Inti) | Laboran menyusun dan mengajukan penetapan jadwal periode; pejabat berwenang mengesahkannya dengan berkas bertanda tangan | Laboran, KaLab | PKG-15 C1, bukti 4 |
| KF-PRK-07 (E, Inti) | Sistem menerbitkan jadwal periode sebagai PDF untuk ditandatangani | KaLab | PKG-15 C1 |
| KF-PRK-08 (E, Inti) | Laboran mencatat pengajuan pemakaian laboratorium (pemohon, keperluan, ruang, tanggal, jam, jumlah peserta, kebutuhan fasilitas); sistem memperingatkan kelebihan kapasitas | Laboran | PKG-15 bukti 1–2 |
| KF-PRK-09 (E, Inti) | KaLab menyetujui atau menolak pemakaian laboratorium dengan alasan; penolakan karena bentrok tercatat sebagai rekaman konflik | KaLab | PKG-15 bukti 2, 5 |
| KF-PRK-10 (E, Inti) | Sistem menampilkan jadwal terpadu per ruang berisi sesi dan pemakaian yang disetujui | Pengguna sistem | PKG-15 bukti 1 |
| KF-PRK-11 (E, Inti) | Sistem menampilkan rekaman konflik jadwal beserta penyelesaiannya | KaLab | PKG-15 bukti 5 |
| **B. Versi Modul (PKG-15, 16, 17, 19\)** |  |  |  |
| KF-PRK-12 (E, Inti) | Dosen koordinator mata kuliah menerbitkan versi modul per periode berisi berkas atau tautan, nomor versi, rubrik, daftar perangkat lunak, daftar bahan per pertemuan beserta jumlah per mahasiswa, dan catatan revisi untuk versi kedua dan seterusnya | Dosen | PKG-15 C4; PKG-16 S3; PKG-17 B1; PKG-19 P2 |
| KF-PRK-13 (H, Inti) | Sistem menjaga satu versi berlaku per mata kuliah per periode; versi lama berstatus Diganti | Sistem | PKG-15 C4, ISO 7.2.1.3 |
| KF-PRK-14 (E, Inti) | Dosen, asisten, dan laboran membuka versi modul berlaku untuk mata kuliah yang diampu, diasistensi, atau diperiksa kesiapannya sebelum sesi | Dosen, Asisten, Laboran | PKG-15 C4 ("dapat diakses") |
| **C. Kesiapan Sarana dan Bahan (PKG-16, 17\)** |  |  |  |
| KF-PRK-15 (E, Inti) | Laboran mencatat pemeriksaan kesiapan satu sesi luring sebelum jam mulai dengan butir per kategori dan hasil setiap butir | Laboran | PKG-16 S1–S2 |
| KF-PRK-16 (H, Inti) | Sistem membuat butir perangkat lunak, serta butir bahan untuk pertemuan itu, dari versi modul yang berlaku | Sistem | PKG-16 S3, PKG-17 B1 |
| KF-PRK-17 (E, Inti) | Laboran menandai lisensi sah untuk perangkat lunak berbayar | Laboran | PKG-16 S3, bukti 4 |
| KF-PRK-18 (E, Inti) | Laboran mencatat keputusan siap, siap setelah perbaikan, atau tunda; keputusan tunda diteruskan menjadi pengajuan perubahan sesi | Laboran | PKG-16 S4, bukti 6 |
| KF-PRK-19 (E, Inti) | Laboran mencatat butir bahan: jumlah tersedia, kondisi, label, kedaluwarsa, dan substitusi beserta alasannya | Laboran | PKG-17 B2–B3 |
| KF-PRK-20 (E, Inti) | Dosen kelas menyetujui substitusi bahan | Dosen | PKG-17 B3 |
| KF-PRK-21 (E, Pelengkap) | Sistem menampilkan rekap kesiapan per ruang dan keputusan tunda per periode | KaLab | Pemantauan |
| **D. Pelaksanaan Sesi (PKG-18)** |  |  |  |
| KF-PRK-22 (E, Inti) | Petugas Praktikum mengisi jurnal sesi: jam mulai dan selesai aktual, topik, versi modul yang dipakai, jumlah praktikan hadir, tautan presensi SIMPEL, kendala, dan foto; identitas sesi diambil dari data sesi | Petugas Praktikum | PKG-18 C1–C4, bukti 2, 4 |
| KF-PRK-23 (E, Inti) | Petugas Praktikum mencatat presensi dosen, asisten, dan laboran dengan tingkat kehadiran | Petugas Praktikum | PKG-18 C5, bukti 3 |
| KF-PRK-24 (E, Inti) | Petugas Praktikum mencatat entri *log book* (waktu dan uraian kegiatan) | Petugas Praktikum | PKG-18 C5, bukti 5 |
| KF-PRK-25 (E, Inti) | Petugas Praktikum mengirim jurnal; sistem menolak jam tidak valid, jurnal ganda, atau presensi yang belum lengkap, dan jurnal yang dikirim dosen kelas langsung terverifikasi | Petugas Praktikum, Sistem | PKG-18 C1, C3, C5 |
| KF-PRK-26 (H, Inti) | Sistem memperbarui status sesi dari jurnal yang diverifikasi dan perubahan yang disetujui | Sistem | PKG-18 C1–C2 |
| KF-PRK-27 (E, Inti) | Dosen pengampu, Petugas Praktikum, atau laboran mengajukan perubahan sesi (pindah, daring, atau batal) dengan alasan dan usulan pengganti | Petugas Praktikum, Dosen, Laboran | PKG-18 bukti 6–7 |
| KF-PRK-28 (E, Inti) | KaLab menyetujui atau menolak perubahan sesi; bila disetujui dengan pengganti, sistem membangkitkan sesi pengganti yang merujuk sesi asal | KaLab | PKG-18 C2, bukti 6–7 |
| KF-PRK-29 (E, Pelengkap) | Sistem menampilkan rekap keterlaksanaan per kelas | KaLab | Pemantauan |
| KF-PRK-30 (H, Pelengkap) | Sistem menandai jurnal yang dikirim melewati batas hari | Sistem | ISO 7.5.1 |
| **E. Penilaian Individual (PKG-19)** |  |  |  |
| KF-PRK-31 (E, Inti) | Dosen atau laboran mencatat penilaian kelas berupa tautan LeADS dan catatan moderasi; rubrik diambil dari versi modul dan nilai tidak disalin | Dosen, Laboran | PKG-19 P1–P2, bukti 1–2, 5 |
| KF-PRK-32 (E, Pelengkap) | Sistem menampilkan kelas yang belum memiliki tautan penilaian, rubrik, atau rekap kelengkapan | KaLab | Pemantauan |
| **F. Kepuasan Pengguna (PKG-20)** |  |  |  |
| KF-PRK-33 (E, Inti) | KaLab menyusun survei periode: jenis responden, populasi, target respons, tanggal buka dan tutup, serta butir skala beraspek dan butir terbuka | KaLab | PKG-20 K1–K2 |
| KF-PRK-34 (E, Inti) | KaLab menetapkan survei sebelum tanggal buka; sistem menolak survei yang belum lengkap | KaLab, Sistem | PKG-20 K1–K2 |
| KF-PRK-35 (E, Inti) | Responden mengisi survei tanpa nama melalui tautan | Responden | PKG-20 K3, bukti 5 |
| KF-PRK-36 (E, Inti) | KaLab mencatat evaluasi survei berupa kesimpulan keenam aspek dan rencana tindak lanjut (aspek, prioritas, tindakan, penanggung jawab, tenggat) | KaLab | PKG-20 K3–K4, bukti 4, 6 |
| KF-PRK-37 (E, Inti) | KaLab menilai efektivitas setiap tindak lanjut berdasarkan perbandingan rerata aspek dengan survei periode berikutnya | KaLab | PKG-20 K4 |
| KF-PRK-38 (E, Inti) | Sistem menampilkan rekap hasil per aspek dan perbandingan antarperiode | KaLab | PKG-20 bukti 2–5, K3–K4 |
| **G. Status Monev dan Bukti** |  |  |  |
| KF-PRK-39 (H, Inti) | Sistem menghitung persentase PKG-15 sampai PKG-18 per periode sampai tanggal acuan beserta daftar unit yang tidak memenuhi; PKG-17 dinyatakan tidak berlaku bila tidak ada sesi berbahan | Sistem | PKG-15 sampai PKG-18 |
| KF-PRK-40 (H, Inti) | Sistem menghitung persentase kelas berbukti PKG-19 dan, bila ada rekap, persentase indikatif praktikan yang dinilai lengkap | Sistem | PKG-19 |
| KF-PRK-41 (H, Inti) | Sistem menampilkan kriteria tertinggi K1–K4 PKG-20 yang lengkap secara data pada setiap survei beserta tautan buktinya | Sistem | PKG-20 |
| KF-PRK-42 (E, Inti) | KaLab menerbitkan laporan bukti per indikator per periode sebagai PDF untuk penilai | KaLab | Semua indikator |
| KF-PRK-43 (E, Inti) | KaLab mengatur ambang durasi minimal sesi, batas hari pengisian jurnal, dan sah tidaknya sesi daring | KaLab | PKG-18 C2–C3 |
| KF-PRK-44 (H, Inti) | Sistem mencatat jejak perubahan *field* penting dan menolak penghapusan rekaman bukti | Sistem | Keterlacakan bukti |
| **H. Tambahan dari Tabel Status × Transisi dan Kontrak Data** |  |  |  |
| KF-PRK-45 (H, Inti) | Saat penetapan jadwal dicabut, sesi periode itu terbaca belum dipublikasikan tanpa mengubah statusnya | Sistem | PKG-15 C1 (jadwal sah) |
| KF-PRK-46 (H, Inti) | Saat perubahan sesi ditolak, sesi tidak lagi terbaca ditunda tanpa mengubah statusnya | Sistem | PKG-18 C1–C2 |
| KF-PRK-47 (E, Pelengkap) | Pengaju menarik pengajuan pemakaian laboratorium atau perubahan sesi sebelum diputuskan | Petugas Praktikum | Pemantauan |
| KF-PRK-48 (E, Pelengkap) | KaLab membatalkan penetapan survei sebelum tanggal buka | KaLab | PKG-20 K1 |
| KF-PRK-49 (H, Pelengkap) | Sistem memberi notifikasi kepada penyetuju saat ada pengajuan dan kepada pengaju saat ada keputusan | Sistem | Pemantauan |
| KF-PRK-51 (H, Pelengkap) | Sistem menandai petugas hadir yang tidak ada di penugasan SDM dan petugas yang ditugaskan tetapi tidak hadir, tanpa menolak jurnal | Sistem | Pemantauan; PKG-04 |
| KF-PRK-52 (H, Pelengkap) | Sistem membaca ketersediaan alat di ruang sesi dari data alat bersama sebagai peringatan dan isian awal jumlah stasiun kerja | Sistem | PKG-16 S2, bukti 2 |
| **I. Tambahan dari Wawancara KaLab** |  |  |  |
| KF-PRK-53 (E, Inti) | Dosen kelas memverifikasi jurnal yang dikirim asisten atau laboran; setelah diverifikasi, sesi menjadi Terlaksana | Dosen | PKG-18 C1, C5 |
| KF-PRK-54 (E, Inti) | Dosen kelas mengembalikan jurnal yang tidak sesuai dengan alasan wajib; jurnal kembali ke Draf dan riwayatnya tercatat | Dosen | PKG-18 C1 |
| KF-PRK-55 (E, Pelengkap) | Dosen atau petugas bermandat melampirkan rekap kelengkapan penilaian per kelas berupa berkas rekap dan jumlah praktikan yang dinilai lengkap, tanpa data per praktikan | Dosen, Laboran | PKG-19 P1–P4 (indikatif) |

## **Lampiran 3: Surat Permohonan Riset**

Surat permohonan riset kepada Dekan FIK yang telah ditandatangani dilampirkan pada halaman berikut. Surat tersebut dibuat pada 19 November 2026 dengan judul usulan awal, yaitu Kustomisasi Modul Odoo untuk Pengelolaan Pelaksanaan Praktikum Berbasis Instrumen Monev Laboratorium (Studi Kasus: Laboratorium Fakultas Ilmu Komputer UPN "Veteran" Jakarta). Judul tersebut kemudian diringkas menjadi judul proposal ini agar memenuhi batas panjang judul pada templat, tanpa mengubah lingkup penelitian.
