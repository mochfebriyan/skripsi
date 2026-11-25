# Design Class Diagram Modul Pelaksanaan Praktikum

16 November 2026 · Herrens · PKG-15, 16, 17, 18, 19, 20

**Status: DRAF.** Langkah 10 (terakhir) alur rancangan TO-BE ([CLAUDE.md](../../CLAUDE.md) bagian 4). **Masuk proposal** Bab II 2.3 (*class diagram*). Dasar implementasi addon `labfik_praktikum` dan model Praktikum di `labfik_core` (Odoo 17 Community).

**Diperbarui 20 November 2026** setelah wawancara KaLab ([rekonsiliasi](../analisis/rekonsiliasi-wawancara-kalab-praktikum.md)): verifikasi jurnal oleh dosen kelas (`state` + `diverifikasi`, `action_verifikasi()`, `action_kembalikan(alasan)`, model log `labfik.praktikum.jurnal.riwayat`); impor nilai dan `labfik.praktikum.penilaian.baris` dihapus, diganti rekap kelengkapan per kelas (O); `prk_batas_lulus` dihapus; Versi Modul + `catatan_revisi`, `_cek_koordinator()`; Pemakaian Lab + `jumlah_peserta`, `kebutuhan_fasilitas`, `melebihi_kapasitas`; `jenis_responden` + `pengguna_ruang`. Kontrak Core tidak berubah. Rincian di bagian 8.

Diagram: [class-praktikum.drawio](class-praktikum.drawio), 5 halaman (DCD-1 s.d. DCD-5). Skrip pembuatnya: [tools/drawio/praktikum/design_class.py](../tools/drawio/praktikum/design_class.py) (mesin gambar dari `contoh-tata-kelola/design_class.py` branch `febriyan-skripsi`; prefiks `prk-dcd`, penempatan label, dan data diganti). `validate.py` dengan prefiks `prk-`: **OK** di kelima halaman; [cek_tampilan.py](../tools/drawio/praktikum/cek_tampilan.py): **0** garis menembus kotak lain. Tampilan dicek lewat ekspor PNG draw.io desktop (16 Nov 2026). **Gaya diubah ke polos hitam-putih** (17 Nov 2026, CLAUDE.md bagian 5): tanpa warna, huruf Times New Roman, judul dan catatan dipindah ke halaman `Catatan … (bahan kerja)` di akhir file. Diperiksa ulang 18 Nov 2026: `validate.py` dengan prefiks `prk-` **OK** di semua halaman; `cek_tampilan.py` **0** garis menembus kotak lain. Tampilan di draw.io belum dilihat ulang setelah perubahan gaya. Diperbarui 20 Nov 2026: `validate.py` **OK**, `cek_tampilan.py` **0**; DCD-2 dan DCD-4 dilihat lewat ekspor PNG draw.io desktop.

Sumber: [conceptual-model-praktikum.md](conceptual-model-praktikum.md) (CM-1–4), katalog operasi dan kamus DTO di [ssd-praktikum.md](ssd-praktikum.md), AB-PRK-01–36 di [expanded-use-case-praktikum.md](expanded-use-case-praktikum.md), [kontrak-core.md](kontrak-core.md) (16 November 2026), DCD Tata Kelola (`design-class-tata-kelola.md`, branch `febriyan-skripsi`) untuk mixin Core, dan rancangan SDM (`kontrak-core-sdm.md`, `kebutuhan-sdm.md`, branch `zahir-skripsi`) untuk penugasan petugas.

---

## 1. Aturan yang dipakai

| Aturan | Sumber | Penerapan |
|---|---|---|
| DCD dimulai dari salinan conceptual model, lalu: tambah method, beri arah asosiasi, rinci tipe, ubah struktur bila perlu | Wazlawick §13.6 | Bagian 3 |
| Tanggung jawab diberikan ke objek yang memegang datanya (*delegation*), bukan dikumpulkan di kontroler (*concentration*) | §13.2, §13.5 | Operasi SSD menjadi method model. Contoh: wewenang → `hr.job.punya_wewenang()`; petugas sesi → `labfik.sesi.get_petugas_ditugaskan()` → `labfik.sdm.penugasan`; status monev → `get_cek_monev()`, `berbukti`, `get_kriteria()` di model pemilik data |
| Jenis method: *get/set* atribut, *add/remove* tautan, dan method delegasi | §13.2, Tabel 13–1 | *get/set* dan *add/remove* disediakan ORM Odoo dan tidak digambar; yang digambar: method delegasi, `compute`, `constrains`, *hook*, «override» |
| Arah asosiasi mengikuti arah pesan; controller tidak dirujuk | §13.6 | Many2one dari perujuk ke yang dirujuk (anak → induk, transaksi → master); komposisi = One2many + Many2one |
| Perilaku bersama sebagai *mixin* `AbstractModel`, model turunan memakai `_inherit` | Arahan Pak Widi; CLAUDE.md langkah 10 | Tiga mixin Core dipakai (`approval`, `evidence`, `criteria`) + satu mixin modul (`labfik.praktikum.pengajuan.mixin`) |
| Urutan baku ditulis sebagai **Template Method** dengan **hook**; turunan tidak meng-*override* method utama | CLAUDE.md bagian 8 | `action_putuskan()` (pengajuan), `action_kirim()` (jurnal), `action_sahkan()` (jadwal, milik Core) |
| Model bawaan atau milik addon lain diperluas dengan `_inherit` tanpa `_name` baru, bukan disalin | Keputusan 14 Nov 2026; kontrak Core | `labfik.sesi` (Core), `survey.survey`, `survey.question`, `labfik.jabatan.wewenang` (`selection_add`) |
| Notasi DCD proyek | CLAUDE.md bagian 5 | Jenis kelas hanya lewat stereotype: «AbstractModel» (nama miring) = mixin, «Odoo», «Core»/«SDM»; model baru milik modul tanpa stereotype; perluasan `_inherit` = segitiga kosong berlabel «_inherit»; `+`/`#`, «override», {abstract}, {hook}. Halaman rincian hanya menulis `{inherit: …}` di header, tanpa menggambar ulang mixin Core (sama dengan DCD Tata Kelola) |
| Sweet spot | CLAUDE.md bagian 1 | Struktur dipilih yang paling sederhana selama AB dan kriteria tetap terjaga (bagian 3.2) |

---

## 2. Daftar model

### 2.1 Di addon `labfik_core` (dirancang Praktikum, kontrak C-7–C-9)

| Model | Label | Asal di CM | Isi |
|---|---|---|---|
| `labfik.mata.kuliah` | [M] | MataKuliah | `kode` «unique», `name`, `prodi`, `semester`, `active`; `unlink()` «override» (AB-PRK-31) |
| `labfik.kelas` | [M] | Kelas | `mata_kuliah_id`, `periode_id`, `name`, `jumlah_mahasiswa`, `dosen_koordinator_id`, `dosen_ids`, `active`; unik (MK, periode, nama) |
| `labfik.sesi` | [T] | Sesi | Field tersimpan sesuai kontrak C-9 (`jam_mulai`/`jam_selesai` dari `Interval<Jam>`), `is_diganti` {compute}; `_cek_jam()`, `_cek_pertemuan_unik()` |

### 2.2 Addon `labfik_praktikum` (`depends: ['labfik_core', 'labfik_sdm', 'survey']`)

| Model | `_inherit` | Label | Asal di CM | DCD |
|---|---|---|---|---|
| `labfik.sesi` (perluasan) | `labfik.sesi` | [T] | turunan Sesi | DCD-1 |
| `labfik.praktikum.jadwal` | approval | [T] | PenetapanJadwal | DCD-1 |
| `labfik.praktikum.impor.jadwal` (+ `.baris`) | TransientModel | wizard | — (hasil desain) | DCD-1 |
| `labfik.praktikum.pengajuan.mixin` | AbstractModel, mail.thread | — | Pengajuan + KeputusanPengajuan + Penarikan | DCD-2 |
| `labfik.praktikum.pemakaian` | pengajuan | [T] | PemakaianLab | DCD-2 |
| `labfik.praktikum.perubahan` | pengajuan | [T] | PerubahanSesi + UsulanPengganti | DCD-2 |
| `labfik.praktikum.modul` | mail.thread | [T] | VersiModul | DCD-3 |
| `labfik.praktikum.modul.software`, `.modul.bahan` | — | [T] | KebutuhanSoftware, KebutuhanBahan | DCD-3 |
| `labfik.praktikum.kesiapan` | evidence | [T] | PemeriksaanKesiapan; Sesi `/alat_tidak_tersedia` dipindah ke sini sebagai `alat_tidak_tersedia_ids` {compute} karena hanya dipakai formulir pemeriksaan (O) | DCD-3 |
| `labfik.praktikum.kesiapan.butir` | — | [T] | ButirPemeriksaan + 4 turunan + SubstitusiBahan + PersetujuanSubstitusi | DCD-3 |
| `labfik.praktikum.jurnal` | evidence | [T] | JurnalSesi; keadaan terakhir PengirimanJurnal + PemeriksaanJurnal | DCD-4 |
| `labfik.praktikum.jurnal.riwayat` | — | [T] | Riwayat PengirimanJurnal + PemeriksaanJurnal (kirim, verifikasi, kembalikan) | DCD-4 |
| `labfik.praktikum.jurnal.petugas`, `.jurnal.logbook` | — | [T] | PresensiPetugas, EntriLogBook | DCD-4 |
| `labfik.praktikum.penilaian` | evidence | [T] | PenilaianKelas (+ rekap kelengkapan, O). `.baris` dihapus 20 Nov 2026 | DCD-4 |
| `labfik.praktikum.pengaturan` | Model satu rekaman | [M] | PengaturanPraktikum | DCD-4 |
| `survey.survey` (perluasan) | `survey.survey`, criteria | [T] | Survei + PenetapanSurvei | DCD-5 |
| `survey.question` (perluasan) | `survey.question` | [T] | ButirSurvei | DCD-5 |
| `survey.user_input`, `.line` | bawaan, tidak diperluas | [T] | Respons, Jawaban | DCD-5 |
| `labfik.praktikum.evaluasi.survei` | evidence | [T] | EvaluasiSurvei | DCD-5 |
| `labfik.praktikum.evaluasi.kesimpulan`, `.evaluasi.rtl` | — | [T] | KesimpulanAspek, RencanaTindakLanjut + PenilaianEfektivitas | DCD-5 |
| `labfik.praktikum.monev` | TransientModel (wizard) | [R] | — (status monev hanya hasil hitung) | DCD-5 |

Nama model mengikuti pola `labfik.praktikum.*` (kontrak Core bagian 5) dan nama yang sudah dipakai di kebutuhan dan brief. Tidak ada yang bentrok dengan nama Tata Kelola (CLAUDE.md bagian 6).

**Perluasan Core lewat data** (tidak mengubah Core): `labfik.jabatan.wewenang.jenis_dokumen` `selection_add` {`jadwal_praktikum`, `pemakaian_lab`, `perubahan_sesi`, `survei_kepuasan`} (I-4); data wewenang (Kepala Laboratorium, `mengesahkan`, empat jenis itu) **[KONFIRMASI KaLab]**; grup `labfik_dosen`, `labfik_asisten` (I-5).

---

## 3. Dari conceptual model ke desain (§13.6)

### 3.1 Perubahan struktur

| Perubahan | CM | DCD | Alasan |
|---|---|---|---|
| Generalisasi menjadi *mixin* | Pengajuan (abstrak), RekamanBukti, DokumenDisahkan | `labfik.praktikum.pengajuan.mixin`; `evidence.mixin`, `approval.mixin` (Core) | Odoo mewujudkan generalisasi lintas tabel dengan `AbstractModel` + `_inherit` |
| Kejadian 0..1 menjadi field di model induk | KeputusanPengajuan, Penarikan, SubstitusiBahan, PersetujuanSubstitusi, PenetapanSurvei, PenilaianEfektivitas | `pemutus_id`, `tanggal_putus`, `alasan_tolak`, `karena_bentrok`, `tanggal_tarik`; `alasan_substitusi`, `penyetuju_id`, `waktu_setuju`; `penetap_id`, `tanggal_tetap`; `efektif`, `penilai_id`, `tanggal_nilai` | Setiap kejadian paling banyak satu kali per rekaman, jadi tabel log terpisah tidak memberi manfaat (berbeda dengan `approval.log` yang menyimpan banyak kejadian). Field kejadian `readonly` dan hanya ditulis oleh method `action_*`; riwayat perubahan dicatat `mail.thread` |
| Kejadian berulang menjadi model log | PengirimanJurnal `{ordered} *` + PemeriksaanJurnal (CM-3) | `labfik.praktikum.jurnal.riwayat` (`jenis` {kirim, verifikasi, kembalikan}, `waktu`, `employee_id`, `alasan`) + field keadaan terakhir di jurnal (`waktu_kirim` pertama, `pengirim_id`, `pemverifikasi_id`, `waktu_verifikasi`) | Jurnal bisa dikembalikan dan dikirim ulang berkali-kali (wawancara P11); bila hanya field keadaan terakhir, alasan pengembalian lama hilang (CLAUDE.md bagian 8). Pola sama dengan `approval.log` Core tetapi tanpa cek wewenang jabatan, karena pemeriksa ditentukan per kelas |
| Status turunan disimpan | `/status` Pengajuan, Jurnal, Survei | `state` (pengajuan, jurnal), `status_lab` {compute, store} (survei) | Dipakai untuk filter, *record rule*, dan tampilan daftar. Nilainya tetap hanya diubah oleh method `action_*` (atau `compute` untuk survei), sehingga satu sumber kebenaran tetap terjaga |
| Generalisasi butir menjadi satu model | ButirPemeriksaan + ButirUtilitas, StasiunKerja, Software, Bahan | `labfik.praktikum.kesiapan.butir` dengan `kategori` + `_cek_isian_kategori()` | Subkelas Odoo (`_inherits`) membuat lima tabel untuk satu daftar butir di satu formulir. Satu tabel dengan kategori lebih sederhana dibangun dan dipahami; aturan "atribut per jenis" yang dijaga generalisasi CM dipindah ke `@api.constrains` dan tampilan per kategori (sweet spot) |
| Generalisasi jawaban memakai bawaan | Jawaban → JawabanSkala, JawabanTerbuka | `survey.user_input.line` bawaan | Addon `survey` sudah menyimpan jawaban numerik dan teks; tidak perlu model baru |
| Bagian 0..1 dilebur | UsulanPengganti | `usulan_tanggal`, `usulan_jam_mulai`, `usulan_jam_selesai`, `usulan_ruang_id` di Perubahan | Hanya tiga field; `_cek_usulan()` menjaga "wajib bila pindah" (AB-PRK-12) |
| Asosiasi turunan menjadi field tersimpan | `/sesi_asal` | `labfik.sesi.sesi_asal_id` (Core) | Core tidak bisa membaca Perubahan Sesi di `labfik_praktikum`; kontrak C-9 sudah memuat field ini |
| Asosiasi turunan menjadi method | `/versi_berlaku [periode]`, `/petugas_ditugaskan`, `/survei_berikutnya` | `labfik.praktikum.modul.get_berlaku(mata_kuliah, tanggal)`, `labfik.sesi.get_petugas_ditugaskan()`, `survey.survey.get_survei_berikutnya()` | Bergantung parameter (tanggal) atau melintasi addon; *query* lebih jelas daripada field `compute` |
| Atribut turunan menjadi `compute` | `/is_*`, `/tepat_waktu`, `/terlambat`, `/durasi_memenuhi`, `/berbukti`, `/lengkap`, `/response_rate`, `/rerata*`, `/kriteria_tertinggi` | `compute` (+ `store` atau `search` bila dipakai filter: `is_terpublikasi`, `is_terlewat`, `tepat_waktu`, `terlambat`, `berbukti`, `status_lab`) | — |
| Field hitung Sesi dipindah ke perluasan | `/is_terpublikasi`, `/is_ditunda`, `/is_terlewat`, `/berasisten`, `/melebihi_kapasitas`, `/memenuhi_*` | `labfik.sesi` `_inherit` di `labfik_praktikum` | Datanya ada di Penetapan Jadwal, Perubahan, Jurnal (Praktikum) dan penugasan (SDM). Core hanya `depends: ['hr', 'mail']` (kontrak bagian 1). Hanya `is_diganti` yang di Core |
| Interval menjadi dua field | `Interval<Jam>`, `Interval<Date>` | `jam_mulai`/`jam_selesai` (Float, *widget* jam), `tanggal_buka`/`tanggal_tutup` | Odoo tidak punya tipe interval; aturan `awal < akhir` di `@api.constrains`, cek beririsan di satu method `cek_bentrok`/`cari_bentrok` |
| Riwayat berkas | BerkasNilai `{ordered}` | `berkas_nilai_ids: ir.attachment [*]` | Lampiran bawaan sudah punya `create_date` untuk urutan |
| Singleton menjadi pengaturan | PengaturanPraktikum | `labfik.praktikum.pengaturan` (satu rekaman, data XML, tulis hanya KaLab) | `res.config.settings` hanya bisa disimpan admin Odoo (`execute()` memeriksa `env.is_admin()`) |
| Model hasil desain | — | `labfik.praktikum.impor.jadwal` (+ `.baris`) TransientModel; `labfik.praktikum.monev` TransientModel | Impor dan pratinjau butuh tempat sementara (*wizard*); status monev butuh layanan tanpa tabel (sama dengan `labfik.org.monev` Tata Kelola) |
| Rujukan Personel menjadi atribut bertipe | peran pengaju, pemutus, penyetuju, pengirim, petugas, penetap, pic, penilai, penerbit | `hr.employee` | Model bawaan Odoo boleh ditulis sebagai atribut bertipe (CLAUDE.md bagian 5) |
| Enumerasi menjadi `Selection` | Semua «enumeration» | `fields.Selection` | — |

### 3.2 Pilihan yang ditimbang (sweet spot)

| Pilihan | Diambil | Tidak diambil, karena |
|---|---|---|
| Pengajuan memakai `approval.mixin` Core | Mixin pengajuan sendiri | `approval.mixin` mensyaratkan draf, berkas bertanda tangan, dan riwayat pengesahan; S2 hanya diajukan → diputuskan. Memaksakan `approval.mixin` menambah langkah yang tidak dibutuhkan kriteria mana pun |
| Butir sebagai empat model | Satu model berkategori | Lihat bagian 3.1 |
| Log kejadian generik untuk pengajuan, jurnal, survei | Field + `mail.thread` untuk pengajuan dan survei; log kecil khusus untuk jurnal | Kejadian pengajuan dan survei tidak berulang; jurnal berulang (dikembalikan–dikirim ulang) |
| Verifikasi jurnal memakai `approval.mixin` Core | Tiga `action_*` di jurnal + log kecil | `approval.mixin` mencari pemegang wewenang per jabatan dan meminta berkas bertanda tangan; pemeriksa jurnal adalah dosen kelas Sesi itu (per rekaman), tanpa berkas |
| Menyalin nilai individu dari LeADS (impor nilai) | Tautan LeADS + rekap kelengkapan per kelas (O) | Wawancara P15: nilai individu sebaiknya tidak disalin; mengurangi data pribadi (KNF-PRK-03) |
| Model rekaman konflik | Laporan dari `karena_bentrok` dan perubahan | Tidak ada kriteria yang gagal tanpanya; `karena_bentrok` cukup (KF-PRK-09, 11) |
| Penjadwal (`ir.cron`) untuk terlewat, terlambat, status buka | `compute` dengan `search` | Prinsip "hitung, bukan jadwalkan" (CLAUDE.md bagian 1) |
| Model survei sendiri | Perluas `survey` | Addon LGPL-3 sudah menyediakan formulir publik, token anonim, dan rekap jawaban |

---

## 4. Template Method dan hook

### 4.1 `labfik.praktikum.pengajuan.mixin.action_putuskan(hasil, alasan, karena_bentrok, pengganti=None)`

1. `state` harus `diajukan`.
2. `_cek_wewenang(pemutus)` → `pemutus.job_id.punya_wewenang('mengesahkan', self._jenis_pengajuan())` (AB-PRK-10). Pemutus = `hr.employee` pengguna.
3. Bila `hasil = ditolak`: `alasan` wajib (AB-PRK-10); tulis `state`, `pemutus_id`, `tanggal_putus`, `alasan_tolak`, `karena_bentrok`; ke langkah 7.
4. `_sebelum_disetujui(pengganti)` {hook}: cek bentrok (AB-PRK-01) dan, untuk perubahan, Sesi masih `terjadwal` tanpa jurnal (AB-PRK-12).
5. Tulis `state = disetujui`, `pemutus_id`, `tanggal_putus`.
6. `_efek_disetujui(pengganti)` {hook}.
7. `_beri_tahu()` (O, KF-PRK-49).

| Model | `_jenis_pengajuan()` | `_sebelum_disetujui()` | `_efek_disetujui()` |
|---|---|---|---|
| `labfik.praktikum.pemakaian` | `pemakaian_lab` | `labfik.sesi.cari_bentrok(ruang, tanggal, jam, kecuali=self)` kosong | — (masuk jadwal terpadu lewat `state`) |
| `labfik.praktikum.perubahan` | `perubahan_sesi` | `sesi_id.state == 'terjadwal'`; untuk pindah: `cari_bentrok(pengganti, kecuali=sesi_id)` kosong | pindah → `sesi_id._ganti(tanggal, jam, ruang)` membuat Sesi pengganti (`sesi_asal_id`), Sesi asal `batal`, isi `sesi_pengganti_id`; daring → `moda = daring`; batal → `state = batal` |

### 4.2 Jurnal: `action_kirim()`, `action_verifikasi()`, `action_kembalikan(alasan)`

Diperbarui 20 Nov 2026 (wawancara P11, AB-PRK-35). Ketiganya method biasa di `labfik.praktikum.jurnal` dengan urutan tetap; tidak ada turunan yang meng-*override*-nya.

`action_kirim()`:
1. `state = draf`; `_cek_sesi()`: Sesi `terjadwal`, `is_terpublikasi`, `tanggal ≤ hari ini` (AB-PRK-17).
2. `get_kekurangan()` kosong: presensi dosen dan laboran, asisten bila `sesi_id.berasisten`, `jumlah_hadir`, `topik`, `modul_id`, ≥ 1 log book (AB-PRK-19).
3. Tulis `state = terkirim`, `pengirim_id`; `waktu_kirim` hanya diisi pada pengiriman pertama (dasar `terlambat`, AB-PRK-21 [ASUMSI]); `_catat_riwayat('kirim')`.
4. Bila `_cek_dosen_kelas(pengirim)`: langsung `action_verifikasi()` (V2 UC-PRK-13).

`action_verifikasi()`:
1. `state = terkirim`; `_cek_dosen_kelas(pengguna)`: pengguna termasuk `sesi_id.kelas_id.dosen_ids` (AB-PRK-35).
2. Tulis `state = diverifikasi`, `pemverifikasi_id`, `waktu_verifikasi`; `_catat_riwayat('verifikasi')`.
3. `sesi_id._tandai_terlaksana()`: satu-satunya jalan `state` Sesi menjadi `terlaksana` (aturan pakai Sesi: hanya Praktikum yang mengubah `state`).

`action_kembalikan(alasan)`:
1. `state = terkirim`; `_cek_dosen_kelas(pengguna)`; `alasan` wajib (AB-PRK-35).
2. Tulis `state = draf`; `_catat_riwayat('kembalikan', alasan)`. Jurnal tidak dihapus.
3. `_beri_tahu_pengirim(alasan)` (O): `message_post` ke pengirim.

### 4.3 Hook Core yang diisi

| Model | Hook / abstract | Isi |
|---|---|---|
| `labfik.praktikum.jadwal` (approval) | `_jenis_dokumen()` | `jadwal_praktikum` |
| | `_cek_kelengkapan()` | setiap Kelas periode itu punya Sesi, jumlah mahasiswa, dan dosen kelas (AB-PRK-05) |
| | `_dokumen_diganti()` | tidak diisi (satu aktif per periode, `_cek_satu_aktif_per_periode()`; jadwal yang dicabut disusun ulang sebagai rekaman baru) |
| | `_setelah_disahkan()` | **tidak diisi**: `is_terpublikasi` Sesi dihitung dari `state` jadwal |
| `kesiapan`, `jurnal`, `penilaian`, `evaluasi.survei` (evidence) | `_boleh_dikoreksi()` | kesiapan dan penilaian selalu boleh; jurnal hanya saat `draf` (belum dikirim atau dikembalikan). Jurnal terkirim diperbaiki lewat pengembalian oleh dosen kelas (wawancara P11); jurnal diverifikasi hanya dikoreksi grup KaLab lewat `action_koreksi()` beralasan **[USULAN PENULIS]** |
| `survey.survey` (criteria) | `_cek_k1()`–`_cek_k4()` | K1 `penetap_id` + `tanggal_tetap < tanggal_buka`; K2 `get_kekurangan_penetapan()` kosong; K3 ada respons, `response_rate`, evaluasi tercatat; K4 setiap RTL punya `efektif` (AB-PRK-34) |

---

## 5. Pemetaan operasi SSD → method

### 5.1 Jadwal dan Sesi

| Operasi SSD | Method / ORM |
|---|---|
| `pratinjau_impor` | `labfik.praktikum.impor.jadwal.action_pratinjau()`: `_baca_berkas()` → baris; isi `status`/`pesan` per baris (bentrok `cari_bentrok`, `_cek_terkunci(periode, kelas)`, baris salah, kapasitas). Tidak membuat Sesi |
| `impor_jadwal` | `action_impor()` → `_bangkitkan_sesi(kelas, baris)` untuk baris `siap` (AB-PRK-01–04) |
| `ringkasan_jadwal` | `labfik.praktikum.jadwal.get_ringkasan()` / `impor.jadwal.ringkasan` {compute} |
| `cek_bentrok` | `@model labfik.sesi.cari_bentrok(ruang, tanggal, jam_mulai, jam_selesai, kecuali)` (memeriksa Sesi `terjadwal` bermoda `luring` dan pemakaian `disetujui`) |
| `daftar_sesi(filter)` | `labfik.sesi.search_read()` dengan domain per filter (`is_terpublikasi`, `tanggal`, `jurnal`, `kelas_id.dosen_ids`/penugasan) |
| `status_sesi` | `read(['state', 'is_terpublikasi', 'is_ditunda', 'is_diganti', …])` |
| `buat_penetapan_jadwal` | `labfik.praktikum.jadwal.create()` (`_cek_satu_aktif_per_periode()`); pengajuan dan pengesahan memakai `action_ajukan()`, `action_terbitkan()`, `action_unggah_ttd()`, `action_kembalikan()`, `action_sahkan()`, `action_cabut()` (Core) |
| `rincian_penetapan_jadwal` | `search_read([('periode_id', '=', …)])` |
| `laporan_jadwal` | QWeb report dari `labfik.sesi` + `labfik.praktikum.pemakaian` (`state = disetujui`; ditolak `karena_bentrok` + Sesi `is_diganti` sebagai rekaman konflik) |

### 5.2 Versi Modul

| Operasi SSD | Method / ORM |
|---|---|
| `info_modul` | `search_read()` per (MK, periode) + `_cek_koordinator(employee)` |
| `terbitkan_versi_modul` | `create()` lalu `action_terbitkan()`: `_cek_koordinator` (AB-PRK-09: dosen koordinator MK, atau dosen kelas MK bila belum ada koordinator), `_cek_isi` (AB-PRK-08, termasuk `catatan_revisi` untuk versi kedua dst.), versi `berlaku` lama → `diganti` (AB-PRK-07) |
| `daftar_modul_berlaku` | `search_read([('state', '=', 'berlaku'), …])` + *record rule* dosen/asisten |
| `modul_berlaku` | `@model get_berlaku(mata_kuliah, tanggal)` |

### 5.3 Pengajuan

| Operasi SSD | Method / ORM |
|---|---|
| `ajukan_pemakaian` | `labfik.praktikum.pemakaian.create()` (`_cek_jam_bentrok()`) |
| `ajukan_perubahan` | `labfik.praktikum.perubahan.create()` (`_cek_usulan()`) |
| `daftar_pengajuan(filter)` | `search_read()` pada kedua model menurut filter |
| `rincian_pengajuan` | `read()` |
| `putuskan_pengajuan` | `action_putuskan(hasil, alasan, karena_bentrok, pengganti)` (bagian 4.1) |
| `tarik_pengajuan` (O) | `action_tarik()` |

### 5.4 Kesiapan

| Operasi SSD | Method / ORM |
|---|---|
| `form_kesiapan` | `@model labfik.praktikum.kesiapan.get_form(sesi)`; bagian Alat (O, KF-PRK-52) dari `_compute_ketersediaan_alat()` → `alat_tidak_tersedia_ids`, `jumlah_pc_tersedia`; `workstation_count` dibaca dari `labfik.ruang` |
| `keputusan_tersedia` | `@model get_keputusan_tersedia(hasil_butir)` |
| `catat_pemeriksaan` | `@model catat(sesi, hasil_butir, keputusan)` → `create()` dengan `butir_ids`; `_cek_keputusan()` |
| `rincian_pemeriksaan` | `search_read([('sesi_id', '=', …)])` |
| `daftar_substitusi` | `labfik.praktikum.kesiapan.butir.search_read([('status_substitusi', '=', 'menunggu'), ('kesiapan_id.sesi_id.kelas_id.dosen_ids.user_id', '=', uid)])` |
| `setujui_substitusi` | `action_setujui_substitusi()` |

### 5.5 Pelaksanaan Sesi

| Operasi SSD | Method / ORM |
|---|---|
| `konteks_jurnal` | `@model labfik.praktikum.jurnal.get_konteks(sesi)` → `sesi.get_modul_berlaku()`, `sesi.get_petugas_ditugaskan()` |
| `simpan_jurnal` | `create()` / `write()` saat `state = draf` |
| `rincian_jurnal` | `search_read([('sesi_id', '=', …)])` |
| `cek_kelengkapan_jurnal` | `get_kekurangan()` |
| `kirim_jurnal` | `action_kirim()` (bagian 4.2) |
| `verifikasi_jurnal` | `action_verifikasi()` (bagian 4.2; UC-PRK-29) |
| `kembalikan_jurnal` | `action_kembalikan(alasan)` (bagian 4.2; UC-PRK-29 varian) |
| `laporan_pelaksanaan` (O) | QWeb report dari kesiapan dan jurnal |

### 5.6 Penilaian Individual

| Operasi SSD | Method / ORM |
|---|---|
| `catat_penilaian_kelas` | `labfik.praktikum.penilaian.create()` / `write()`; rekap kelengkapan (O) lewat `berkas_rekap`, `jumlah_lengkap` (`_cek_rekap()`) |
| `rincian_penilaian_kelas` | `search_read([('kelas_id', '=', …)])` |
| ~~`impor_nilai`~~, ~~`status_praktikan`~~ | Dihapus 20 Nov 2026 bersama UC-PRK-18 |

### 5.7 Kepuasan Pengguna

| Operasi SSD | Method / ORM |
|---|---|
| `buat_survei` | `survey.survey.create()` |
| `simpan_butir_survei` | `write({'question_and_page_ids': [...]})` |
| `rincian_survei` | `read()` |
| `cek_kelengkapan_survei` | `get_kekurangan_penetapan()` |
| `tetapkan_survei` | `action_tetapkan()` |
| `batalkan_penetapan_survei` (O) | `action_batalkan_penetapan()` |
| `formulir_survei`, `kirim_respons` | Controller publik bawaan addon `survey` (token); `_create_answer()` «override» menolak di luar `tanggal_buka`–`tanggal_tutup` |
| `daftar_survei(filter)` | `search_read()` dengan domain `status_lab` / `status_buka` |
| `rekap_survei` | `get_rekap()` |
| `catat_evaluasi_survei` | `labfik.praktikum.evaluasi.survei.create()` dengan `kesimpulan_ids`, `rtl_ids` |
| `status_survei` | `read(['status_lab'])` + `get_kriteria(tanggal_acuan)` |
| `banding_rtl` | `read(['rerata_sebelum', 'rerata_sesudah'])` pada `rtl_ids` |
| `nilai_efektivitas` | `labfik.praktikum.evaluasi.survei.action_nilai_efektivitas(nilai)` |
| `laporan_survei` | QWeb report dari survei, evaluasi, RTL |

### 5.8 Status monev, bersama, CRUDL

| Operasi SSD | Method / ORM |
|---|---|
| `status_monev` | `@model labfik.praktikum.monev.get_status(periode, tanggal_acuan)` → `_persentase(pkg)` memanggil `labfik.sesi.get_cek_monev(pkg)` per Sesi; `_status_pkg19()` membaca `penilaian.berbukti` dan (O) `jumlah_lengkap` ÷ `kelas_id.jumlah_mahasiswa`; PKG-20 `survey.get_kriteria()` |
| `terbitkan_laporan_bukti` | `@model terbitkan_laporan_bukti(periode, tanggal_acuan)` → QWeb report |
| `koreksi_rekaman` | `evidence.mixin.action_koreksi(nilai, alasan)` |
| `buat_/ubah_/rincian_/daftar_<konsep>` (Mata Kuliah, Kelas) | `create()`, `write()`, `read()`, `search_read()` |
| `hapus_<konsep>` | `unlink()` «override» (AB-PRK-31) |
| `arsipkan_<konsep>` | `action_archive()` (`active`) |
| `rincian_pengaturan`, `ubah_pengaturan` | `labfik.praktikum.pengaturan.get_pengaturan()` / `write()` |

Semua 21 command, 32 query khusus, 6 operasi pola «CRUDL», dan 2 operasi pengaturan terpetakan. Penyimpangan CQS `create()` Odoo diterima, sama dengan Tata Kelola (SSD bagian 5).

---

## 6. Pemetaan aturan bisnis → mekanisme Odoo

| AB | Mekanisme | Tempat |
|---|---|---|
| AB-PRK-01 | `cari_bentrok()` (Sesi bermoda `luring` yang tidak `batal` + pemakaian `disetujui`) dipanggil `action_pratinjau()`, `_cek_jam_bentrok()` @constrains, dan *hook* `_sebelum_disetujui()` | `labfik.sesi` (perluasan), impor, pemakaian, perubahan |
| AB-PRK-02 | `_cek_pertemuan_unik()` @constrains (Sesi tanpa `sesi_asal_id`); `_bangkitkan_sesi()` memberi jenis UTS/UAS pada pertemuan 8 dan 16 | `labfik.sesi` (Core), impor |
| AB-PRK-03 | `melebihi_kapasitas` {compute}; status baris impor; peringatan `melebihi_kapasitas` pemakaian (`jumlah_peserta` > `ruang_id.kapasitas`) | `labfik.sesi` (perluasan), impor, `labfik.praktikum.pemakaian` |
| AB-PRK-04 | `_cek_terkunci(periode, kelas)`: terkunci bila periode punya jadwal `diajukan`/`disahkan` ; Sesi yang sudah dirujuk jurnal, kesiapan, atau perubahan dilewati (FK `ondelete=restrict`); `unlink()` «override» Sesi | impor, `labfik.sesi` (perluasan) |
| AB-PRK-05 | `_cek_kelengkapan()` (Sesi, `jumlah_mahasiswa`, `dosen_ids`) + `_cek_satu_aktif_per_periode()` @constrains (paling banyak satu jadwal berstatus `draf`/`diajukan`/`disahkan` per periode); wewenang lewat `approval.mixin` | `labfik.praktikum.jadwal` |
| AB-PRK-06 | `is_terpublikasi` {compute, search}; `tanggal_publikasi` Sesi {compute}: `tanggal_sah` terkecil dari penetapan periode itu yang ≥ `create_date` Sesi | `labfik.sesi` (perluasan), jadwal |
| AB-PRK-07 | `action_terbitkan()` mengganti versi `berlaku` lama | `labfik.praktikum.modul` |
| AB-PRK-08 | `_cek_isi()` @constrains; `write()` «override» menolak perubahan isi setelah terbit + `_sql_constraints` unique(MK, periode, nomor_versi) | `labfik.praktikum.modul` |
| AB-PRK-09 | `_cek_koordinator()` di `action_terbitkan()` + *record rule* grup dosen; `penerbit_id` dan `tanggal_terbit` readonly = persetujuan modul | `labfik.praktikum.modul` |
| AB-PRK-10 | `_cek_wewenang()` + alasan wajib di `action_putuskan()` | pengajuan mixin |
| AB-PRK-11 (O) | `action_tarik()`: pengaju (atau laboran pencatat), hanya saat `diajukan` | pengajuan mixin |
| AB-PRK-12 | `_cek_usulan()` @constrains (Sesi `terjadwal` tanpa jurnal); `_sebelum_disetujui()`; `_efek_disetujui()` | `labfik.praktikum.perubahan` |
| AB-PRK-13 | `_sql_constraints` unique(sesi_id); `_cek_sesi()` @constrains (Sesi `terjadwal` dan `is_terpublikasi`; ditambahkan saat audit 16 Nov 2026); `tepat_waktu` {compute, store} | `labfik.praktikum.kesiapan` |
| AB-PRK-14 | `get_form()` dari `sesi.get_modul_berlaku()`; `_cek_isian_kategori()` (lisensi software berbayar); bagian Alat (O): `_compute_ketersediaan_alat()` hanya memanggil `labfik.alat.check_ketersediaan_sesi()` dan tidak menulis ke `labfik.alat` (I-13) | kesiapan, butir |
| AB-PRK-15 | `_cek_keputusan()` @constrains; `get_keputusan_tersedia()` | `labfik.praktikum.kesiapan` |
| AB-PRK-16 | `_cek_substitusi()` @constrains; `action_setujui_substitusi()` hanya dosen kelas; `_cek_keputusan()` | butir, kesiapan |
| AB-PRK-17 | `_sql_constraints` unique(sesi_id); `_cek_sesi()` | `labfik.praktikum.jurnal` |
| AB-PRK-18 | `_cek_jam()` @constrains | `labfik.praktikum.jurnal`, `labfik.sesi` |
| AB-PRK-19 | `get_kekurangan()` di `action_kirim()` | `labfik.praktikum.jurnal` |
| AB-PRK-20 (O) | `sesuai_penugasan` {compute} dari `sesi.get_petugas_ditugaskan()` | `labfik.praktikum.jurnal.petugas` |
| AB-PRK-21 (O) | `terlambat` {compute, store} dari `batas_hari_jurnal` dan `waktu_kirim` pertama | `labfik.praktikum.jurnal` |
| AB-PRK-35 | `action_verifikasi()`, `action_kembalikan(alasan)` dengan `_cek_dosen_kelas()`; langkah 4 `action_kirim()`; `_tandai_terlaksana()` hanya dari `action_verifikasi()`; `labfik.praktikum.jurnal.riwayat` | `labfik.praktikum.jurnal` (+ `.riwayat`) |
| AB-PRK-22 | `durasi_memenuhi` {compute}; `get_cek_monev('18')` (moda, `sesi_daring_sah`, pengganti sebelum tanggal selesai periode) | jurnal, `labfik.sesi` (perluasan) |
| AB-PRK-23 | `_sql_constraints` unique(kelas_id); `tautan_leads` `required` | `labfik.praktikum.penilaian` |
| ~~AB-PRK-24~~, ~~AB-PRK-25~~ | Dihapus 20 Nov 2026 bersama impor nilai | — |
| AB-PRK-36 (O) | `_cek_rekap()` @constrains: `berkas_rekap` dan `jumlah_lengkap` diisi bersama, 0 ≤ `jumlah_lengkap` ≤ `kelas_id.jumlah_mahasiswa`; `persen_lengkap` {compute} | `labfik.praktikum.penilaian` |
| AB-PRK-26 | `write()` «override» survei dan butir (terkunci setelah ditetapkan); `action_tetapkan()` → `get_kekurangan_penetapan()` + `penetap.job_id.punya_wewenang('mengesahkan', 'survei_kepuasan')` | `survey.survey` |
| AB-PRK-27 (O) | `action_batalkan_penetapan()`: hanya sebelum `tanggal_buka` | `survey.survey` |
| AB-PRK-28 | `access_mode = 'public'`, tanpa `partner_id`; `_create_answer()` «override» cek masa buka dan menolak pengguna yang tidak publik (bukan uji coba KaLab) | `survey.survey` |
| AB-PRK-29 | `_cek_setelah_tutup()` @constrains (tutup terlewati, `answer_done_count` > 0) + unique(survey_id); `_cek_baris_lengkap()` RTL | evaluasi survei, RTL |
| AB-PRK-30 | `action_nilai_efektivitas()`: survei berikutnya `status_lab ≥ dievaluasi`; `rerata_sebelum`/`rerata_sesudah` {compute} | evaluasi survei, RTL |
| AB-PRK-31 | `evidence.mixin.unlink()` (ditolak) + `action_koreksi()`; `unlink()` «override» master (dirujuk Sesi) | Core mixin, MK, Kelas |
| AB-PRK-32 | `labfik.sesi.get_cek_monev(pkg)` + `monev._persentase(…, tanggal_acuan)` | perluasan Sesi, monev |
| AB-PRK-33 | `penilaian.berbukti` {compute, store} + `monev._status_pkg19()` | penilaian, monev |
| AB-PRK-34 | `criteria.mixin.get_kriteria()` + `_cek_k1()`–`_cek_k4()` | `survey.survey` |

Semua 34 AB yang berlaku terpetakan (AB-PRK-01–23, 26–36; AB-PRK-24 dan 25 dihapus). Aturan pengesahan jadwal AB-01–09 milik Tata Kelola dijalankan `approval.mixin`.

---

## 7. Grup akses dan *record rule*

| Grup | Tempat | Mewarisi | Hak utama di modul ini |
|---|---|---|---|
| `labfik_pengguna` | Core | `base.group_user` | Membaca jadwal terpadu dan modul berlaku |
| `labfik_dosen` | `labfik_praktikum` | `labfik_pengguna` | Menerbitkan modul MK yang dikoordinasi; menyetujui substitusi kelasnya; mengisi, memverifikasi, dan mengembalikan jurnal kelasnya; mengisi penilaian kelasnya; mengajukan perubahan sesi |
| `labfik_asisten` | `labfik_praktikum` | `labfik_pengguna` | Mengisi jurnal kelas yang diasistensi; mengajukan perubahan sesi |
| `labfik_laboran` | Core | `labfik_pengguna` | Impor jadwal, Mata Kuliah, Kelas, penetapan jadwal (draf), pemakaian lab, pemeriksaan kesiapan, jurnal, penilaian. Admin/sekretariat lab yang mengelola formulir, jadwal, dan arsip memakai grup ini (wawancara P19) **[KONFIRMASI kelompok]** |
| `labfik_kalab` | Core | `labfik_laboran` | Memutuskan pengajuan, mengesahkan jadwal, survei dan evaluasi, pengaturan, status monev |
| Admin | `base.group_system` (bawaan) | — | Pengaturan teknis. Aktor "Admin" (kebutuhan bagian 1) tidak butuh grup `labfik_admin` baru |

*Record rule* (KNF-PRK-02): dosen → modul dengan `mata_kuliah_id` pada kelas yang diampu; dosen dan asisten → jurnal Sesi kelasnya (dosen lewat `kelas_id.dosen_ids`, asisten lewat penugasan SDM yang berlaku). Tombol verifikasi dan kembalikan hanya tampil untuk dosen kelas Sesi itu; pemeriksaan tetap di `_cek_dosen_kelas()` karena *record rule* tidak membatasi tombol. Hak **memutuskan/mengesahkan** tetap dicek lewat `labfik.jabatan.wewenang`, bukan grup.

---

## 8. Perubahan dibanding versi sebelumnya

Belum ada DCD sebelumnya untuk modul ini. Perubahan pada langkah sebelumnya yang ditemukan saat menyusun DCD:

| Dokumen | Perubahan | Alasan |
|---|---|---|
| [conceptual-model-praktikum.md](conceptual-model-praktikum.md) + diagram | + `KeputusanPengajuan.karena_bentrok`, + `ButirBahan.tanggal_kedaluwarsa` | KF-PRK-09 dan KF-PRK-19 (lapis Inti) belum tertangkap di CM versi pertama (temuan 5.2 no. 8 di dokumen CM) |
| [ssd-praktikum.md](ssd-praktikum.md) + SSD-4 | `putuskan_pengajuan(…, karena_bentrok, …)`; `dto_rincian_pengajuan` + `karena_bentrok`; `dto_hasil_butir` + `tanggal_kedaluwarsa` | Sama. Nama dan jumlah operasi tidak berubah |

**Revisi audit lintas-branch, 16 Nov 2026** ([audit-praktikum.md](audit-praktikum.md)):

| Bagian | Sebelum | Sesudah | Alasan |
|---|---|---|---|
| `labfik.praktikum.jadwal` (DCD-1) | `_cek_satu_per_periode()` | `_cek_satu_aktif_per_periode()`: jadwal `dicabut` tidak dihitung | Jalan buntu: setelah jadwal dicabut (KF-PRK-45) jadwal baru tidak bisa disusun (AB-PRK-05) |
| Impor jadwal (DCD-1) | `_cek_terkunci(kelas)`: kelas yang sudah punya Sesi saat jadwal disahkan | `_cek_terkunci(periode, kelas)`: seluruh periode terkunci selama jadwal `diajukan`/`disahkan` | Kelas baru yang diimpor setelah pengesahan akan terbaca terpublikasi tanpa ada di jadwal bertanda tangan (PKG-15 C1, AB-PRK-04) |
| `labfik.sesi.cari_bentrok()` (DCD-1) | Semua Sesi `terjadwal` | Hanya Sesi `terjadwal` bermoda `luring` | Sesi daring tidak memakai ruang (AB-PRK-01) |
| `labfik.praktikum.kesiapan` (DCD-3) | Tanpa cek Sesi | + `_cek_sesi()` @constrains | Bagian "untuk Sesi yang terpublikasi" di AB-PRK-13 belum punya mekanisme |
| `labfik.praktikum.kesiapan` (DCD-3), pengecekan ulang alat dan bahan Core | `labfik.alat` tidak dipakai | + `alat_tidak_tersedia_ids` Many2many `labfik.alat` {compute}, `jumlah_pc_tersedia` Integer {compute}, `_compute_ketersediaan_alat()` (O); stub «Core» `labfik.alat` | Aturan pakai domain aset di kontrak Core (Praktikum mengecek PC/alat lewat `labfik.alat`); KF-PRK-52. Hanya membaca, tanpa tabel baru dan tanpa dependensi ke addon Aset |
| Bagian 5.1 | Operasi Tata Kelola tanpa kembalikan dan cabut | + `action_kembalikan()`, `action_cabut()` | Pencabutan jadwal dipakai KF-PRK-45 |
| Isu 10 no. 6 | Rekomendasi SDM memakai `is_terpublikasi` (lewat CM) | SDM cukup `state` Core | `is_terpublikasi` ada di `labfik_praktikum`, tidak terbaca SDM (I-7) |

**Revisi setelah wawancara KaLab, 20 Nov 2026** ([rekonsiliasi](../analisis/rekonsiliasi-wawancara-kalab-praktikum.md)):

| Bagian | Sebelum | Sesudah | Dasar |
|---|---|---|---|
| `labfik.praktikum.jurnal` (DCD-4) | `state` {draf, terkirim}; `action_kirim()` langsung `_tandai_terlaksana()` | `state` {draf, terkirim, diverifikasi}; + `pemverifikasi_id`, `waktu_verifikasi`, `action_verifikasi()`, `action_kembalikan(alasan)`, `_cek_dosen_kelas()`, `_catat_riwayat()`, `_beri_tahu_pengirim()` (O); Sesi `terlaksana` saat verifikasi | R2; AB-PRK-35; KF-PRK-53, 54 |
| + `labfik.praktikum.jurnal.riwayat` (DCD-4) | — | Model log kejadian kirim/verifikasi/kembalikan | R2; CLAUDE.md bagian 8 |
| `labfik.praktikum.penilaian` (DCD-4) | `berkas_nilai_ids`, `action_impor_nilai()`, `get_status_praktikan()`; model `.baris` | Dihapus; + `berkas_rekap`, `jumlah_lengkap`, `persen_lengkap` (O), `_cek_rekap()` | R3; AB-PRK-36; KF-PRK-55 |
| `res.config.settings` (DCD-4) | `prk_batas_lulus` | Dihapus (tidak ada nilai di sistem) | R3 |
| `labfik.praktikum.modul` (DCD-3) | `_cek_pengampu()` | + `catatan_revisi`; `_cek_koordinator()` | R4; AB-PRK-08, 09 |
| `labfik.praktikum.pemakaian` (DCD-2) | 5 field | + `jumlah_peserta`, `kebutuhan_fasilitas`, `melebihi_kapasitas` {compute} | R8; AB-PRK-03 |
| `survey.survey` (DCD-5) | `jenis_responden` {praktikan, dosen, asisten} | + `pengguna_ruang` | R11 |

**Perbaikan logika, 25 Nov 2026** (audit; aturan dijalankan dengan [cek_logika.py](../tools/praktikum/cek_logika.py): 52 skenario dan 13 kondisi status monev lolos):

| Bagian | Sebelum | Sesudah | Alasan |
|---|---|---|---|
| `labfik.praktikum.modul.bahan` (DCD-3) | `jumlah_per_mahasiswa` | + `pertemuan_ke` | KF-PRK-12 dan analisis PKG-17 meminta bahan per pertemuan; tanpa ini semua sesi MK itu terhitung berbahan |
| `labfik.praktikum.kesiapan.keputusan` (DCD-3) | wajib | `[0..1]` | Pemeriksaan tersimpan tanpa keputusan selama substitusi menunggu (AB-PRK-15, 16) |
| `_cek_sesi()` kesiapan; `get_kekurangan()` jurnal | Semua sesi | Pemeriksaan hanya sesi luring; presensi laboran wajib hanya untuk sesi luring | Sesi daring tidak memakai ruang lab (AB-PRK-13, 19; OD-16) |
| `labfik.sesi` perluasan (DCD-1) | — | + `@model get_jadwal_terpadu(awal, akhir)` | Laporan Jadwal (UC-PRK-10): sesi luring + pemakaian disetujui dalam satu daftar (PKG-15 bukti 1) |
| `sesi_view_calendar` (DCD-1) | Kalender Jadwal Terpadu | Kalender Sesi | Kalender hanya memuat sesi; jadwal terpadu ada di Laporan Jadwal |
| `labfik.praktikum.evaluasi.survei` (DCD-5) | — | + `_cek_enam_aspek()` | AB-PRK-29; PKG-20 bukti 4 |
| `labfik.praktikum.monev` (DCD-5) | `_persentase(pkg, periode)` | + `tanggal_acuan`; + `_status_pkg20(periode, tanggal_acuan)` | AB-PRK-32, 34 |
| `kesiapan_view_form`, `evaluasi_survei_view_form` | — | Kolom butir dilengkapi (`kondisi_baik`, `berlabel`, `bahan_pengganti_id`); kesimpulan menjadi bagian isi, bukan tab | Sesuai wireframe |

**Lapisan antarmuka, 20 Nov 2026** (catatan bimbingan 19 Nov 2026; bagian 11):

| Bagian | Sebelum | Sesudah | Dasar |
|---|---|---|---|
| DCD-1 s.d. DCD-5 | Hanya kelas model | + 6 kelas view inti (V1–V6) dengan garis «view» ke model utamanya | Arahan Pak Widi; Wazlawick §16.3, §16.6 |
| `labfik.sesi` (perluasan) | Tanpa nama tampilan | + `_compute_display_name()` «override» (tidak digambar) | Judul sesi di kalender (11.3) |

---

## 9. Cek silang akhir

| Pemeriksaan | Hasil |
|---|---|
| Setiap konsep CM punya model atau field | Ya (bagian 2.2 kolom "Asal di CM"; bagian 3.1 untuk konsep yang dilebur) |
| Setiap operasi SSD punya method atau ORM | Ya (bagian 5) |
| Setiap AB punya mekanisme | Ya, 34 dari 34 yang berlaku (bagian 6; AB-PRK-24, 25 dihapus, 35, 36 baru) |
| Status sama dengan state machine | Sesi {terjadwal, terlaksana, batal} (S1, I-1); pengajuan {diajukan, disetujui, ditolak, ditarik} (S2); survei {draf, ditetapkan, dievaluasi, siklus_selesai} (S3); versi modul {draf, berlaku, diganti}; jurnal {draf, terkirim, diverifikasi} (S1 catatan, bagian 3.4 proses bisnis) |
| Field warisan tidak ditulis ulang | Ya; field `evidence`/`approval`/`criteria` hanya disebut sebagai catatan miring (mis. `pelapor_id (warisan) = pemeriksa`) |
| Kontrak Core | Field Sesi Core tidak ditambah dari modul lain; perluasan oleh pemilik (Praktikum). Wewenang hanya `selection_add` `jenis_dokumen`. `labfik.bahan` dipakai (C-13). `labfik.alat` (C-10) hanya dibaca lewat `check_ketersediaan_sesi()` (O, KF-PRK-52); `status` alat tidak ditulis (I-13) |
| Kriteria instrumen | PKG-15 C1–C4, 16 S1–S4, 17 B1–B3, 18 C1–C5 → `labfik.sesi.get_cek_monev(pkg)`; PKG-19 → `penilaian.berbukti`, (O) `persen_lengkap`; PKG-20 K1–K4 → `survey._cek_k*()` |
| Setiap UC punya layar | Ya: setiap UC-PRK-01–29 (kecuali 18 yang dihapus) punya minimal satu view atau laporan (bagian 11.2) |
| Data pribadi | Tidak ada nama orang, NIM, atau nomor HP di rancangan; sejak 20 Nov 2026 sistem tidak menyimpan NIM atau nilai individu sama sekali (KNF-PRK-03) |

---

## 10. Isu terbuka

- [ ] Field hitung Sesi ditambahkan `labfik_praktikum` lewat `_inherit`, bukan di Core; kontrak Core C-9 dan bagian 5 (*hook* `_setelah_disahkan()` untuk jadwal) perlu disesuaikan **[KONFIRMASI Febriyan]** (isu CM no. 2)
- [ ] Data wewenang: Kepala Laboratorium `mengesahkan` untuk `jadwal_praktikum`, `pemakaian_lab`, `perubahan_sesi`, `survei_kepuasan` **[KONFIRMASI KaLab]**
- [x] `_boleh_dikoreksi()` jurnal terkirim: diperbaiki lewat pengembalian oleh dosen kelas (wawancara P11, 20 Nov 2026); koreksi jurnal diverifikasi oleh KaLab tetap **[USULAN PENULIS]**
- [ ] Grup admin/sekretariat: memakai `labfik_laboran` atau grup baru **[KONFIRMASI kelompok]**
- [ ] Nama field `survey.survey` bawaan Odoo 17 (`answer_done_count`, `access_mode`, `_create_answer`) perlu dicocokkan dengan kode sumber saat implementasi **[VALIDASI]**
- [ ] Rekaman konflik dari impor tidak tersimpan **[ASUMSI; KONFIRMASI pembimbing]**
- [ ] `kontrak-core-sdm.md` bagian 2.3 masih memakai 6 status Sesi. SDM cukup membaca `state` (Core); `is_terpublikasi` dan atribut hitung lain berada di `labfik_praktikum` dan tidak terbaca SDM **[KONFIRMASI Zahir]** (isu CM no. 7)
- [ ] Data wewenang Praktikum (Kepala Laboratorium, `mengesahkan`, empat `jenis_dokumen`) dan grup `labfik_dosen`/`labfik_asisten` sudah tercatat di kontrak Core bagian 4; kontrak Core bagian 5 masih menulis *hook* `_setelah_disahkan()` "menandai Sesi terpublikasi" **[KONFIRMASI Febriyan]**
- [x] Jadwal terpadu (25 Nov 2026): kalender memuat sesi, sedangkan gabungan sesi dan pemakaian disetujui ditampilkan Laporan Jadwal (`get_jadwal_terpadu()`), sehingga model laporan SQL tidak diperlukan
- [ ] Status monev sebagai laporan QWeb HTML; bila pembimbing meminta tampilan *dashboard*, perlu satu TransientModel tambahan **[USULAN PENULIS]**

---

## 11. Lapisan antarmuka (view)

Ditambahkan 20 November 2026 untuk catatan bimbingan Pak Widi 19 November 2026 (class diagram memuat kelas view; antarmuka memakai view kanban, pivot, tree, dan Gantt), mengikuti [wireframe-CLAUDE.md](../../wireframe-CLAUDE.md). Bagian ini menggantikan [matriks-view-praktikum.md](matriks-view-praktikum.md) sebagai sumber yang berlaku, agar semua rancangan kelas tetap di satu dokumen.

### 11.1 Aturan

| Aturan | Sumber | Penerapan |
|---|---|---|
| Antarmuka diturunkan dari *use case*/SSD | Wazlawick §16.1 | Setiap view menyebut UC yang dilayaninya; view tanpa UC tidak dibuat |
| Komponen *List*, *Details*, *Form* terikat ke kelas DCD | §16.3 | List = view `tree`, Details + Form = view `form`. Satu view milik **satu model utama**; model lain tampil lewat field relasi |
| Pola *master-detail* dan *search* | §16.5 | Form dengan tab One2many (butir kesiapan, petugas dan log book jurnal, kesimpulan dan RTL); view `search` dengan filter dan *group by* |
| Tombol = operasi sistem | §16.6 | Tombol header form memanggil method `action_*` di bagian 5, sehingga keterlacakannya UC → tombol → method → AB |
| *Sweet spot* | CLAUDE.md bagian 1 | Model «CRUDL» cukup list + form. Kanban, calendar, pivot hanya bila menjawab kebutuhan atau bukti tertentu. **Kelas view hanya digambar untuk view inti** (11.4) |

**Notasi kelas view** (juga di halaman catatan drawio): stereotype = jenis view («calendar», «pivot», «kanban», «form»); nama = XML ID `ir.ui.view`; atribut = field yang tampil per bagian layar dan atribut arsitektur view (`date_start`, `default_group_by`, `row/col/measure`); operasi = tombol → method; garis putus-putus «view» = dependensi ke model utama.

**Jenis view Odoo 17 Community** (diperiksa di kode sumber image `odoo:17`, build **17.0-20260908**, 20 November 2026):

| Jenis | Ada di Community | Catatan |
|---|---|---|
| list (`<tree>`), form, kanban, calendar, pivot, graph, search | Ya (`web`) | Kanban: `default_group_by`, `records_draggable` (`kanban_arch_parser.js`). Calendar: `date_start`, `date_stop`, `mode`, `quick_create` (`calendar_arch_parser.js`); context `initial_date` (`calendar_model.js`) |
| gantt | **Tidak** (`web_gantt` tidak ada di image; milik Enterprise) | Tidak dipakai. Jadwal sesi memakai calendar |
| hierarchy | Ya (`web_hierarchy`) | Tidak dipakai: tidak ada Many2one ke model yang sama di modul ini |

### 11.2 Matriks model × jenis view

✓ = disediakan; **E** = tabel anak (*embedded*) di form induk, tanpa menu sendiri; ◐ = perluasan view bawaan (`inherit_id`); — = tidak; **tebal** = view inti yang digambar sebagai kelas view. Semua model yang punya list juga punya view `search`.

| Model | List | Form | Kanban | Calendar | Pivot / Graph | Laporan QWeb | UC |
|---|---|---|---|---|---|---|---|
| `labfik.mata.kuliah` (Core) | ✓ | ✓ | — | — | — | — | UC-PRK-01 |
| `labfik.kelas` (Core) | ✓ | ✓ | — | — | — | — | UC-PRK-02 |
| `labfik.sesi` (Core + perluasan) | ✓ | ✓ | — | **✓ kalender sesi** | **✓ pelaksanaan per kelas** | Laporan jadwal (UC-PRK-10) | UC-PRK-03, 10, 16 |
| `labfik.praktikum.jadwal` | ✓ | ✓ + tab Riwayat | ✓ per status | — | — | Jadwal resmi (UC-02 Tata Kelola) | UC-PRK-04, UC-01–06 |
| `labfik.praktikum.impor.jadwal` (+ `.baris` E) | — | ✓ wizard | — | — | — | — | UC-PRK-03 |
| `labfik.praktikum.pemakaian` | ✓ | ✓ | **✓ per status** | ✓ per ruang | — | — | UC-PRK-07, 08, 09 |
| `labfik.praktikum.perubahan` | ✓ | ✓ | ✓ per status | — | — | — | UC-PRK-14, 15, 09 |
| `labfik.praktikum.modul` (+ `.software`, `.bahan` E) | ✓ | ✓ | — | — | — | — | UC-PRK-05, 06 |
| `labfik.praktikum.kesiapan` (+ `.butir` E) | ✓ | **✓** | — | — | — | — | UC-PRK-11, 12 |
| `labfik.praktikum.jurnal` (+ `.petugas`, `.logbook`, `.riwayat` E) | ✓ | **✓** | ✓ per status | — | — | Laporan pelaksanaan (O) | UC-PRK-13, 29 |
| `labfik.praktikum.penilaian` | ✓ | ✓ | — | — | — | — | UC-PRK-17 |
| `labfik.praktikum.pengaturan` | — | ✓ | — | — | — | — | UC-PRK-28 |
| `survey.survey`, `survey.question` | ◐ | ◐ | — | — | — | Laporan survei (UC-PRK-25) | UC-PRK-19–22, 25 |
| `labfik.praktikum.evaluasi.survei` (+ `.kesimpulan`, `.rtl` E) | ✓ | **✓** | — | — | — | — | UC-PRK-23, 24 |
| `labfik.praktikum.monev` | — | — | — | — | — | Status monev (HTML), laporan bukti (PDF) | UC-PRK-26, 27 |

`labfik.praktikum.monev` adalah wizard (TransientModel) untuk memilih periode dan tanggal acuan; status monev cukup laporan QWeb dari `get_status()`. Formulir survei untuk responden (UC-PRK-22) memakai halaman publik bawaan addon `survey`.

### 11.3 Alasan view tambahan

| View | Model | Isi | Alasan |
|---|---|---|---|
| Calendar | Sesi | `date_start: tanggal`, warna per ruang, panel filter ruang dan kelas | Kalender sesi (UC-PRK-10, PKG-15 C2); **pengganti Gantt**. Jadwal terpadu (sesi + pemakaian) ada di Laporan Jadwal QWeb |
| Pivot | Sesi | Baris kelas, kolom `state`, ukuran jumlah sesi | Laporan pelaksanaan UC-PRK-16 (PKG-18): sesi terlaksana, batal, dan masih terjadwal per kelas |
| Kanban per status | Pemakaian, Perubahan | Kolom diajukan · disetujui · ditolak · ditarik; kartu tidak bisa diseret | KaLab melihat pengajuan yang menunggu keputusan (UC-PRK-08, 15). Status hanya berubah lewat `action_putuskan()` agar cek wewenang (AB-PRK-10) tidak terlewat. Satu pola untuk semua turunan `pengajuan.mixin` |
| Kanban per status | Jurnal | Kolom draf · terkirim · diverifikasi | Dosen melihat jurnal yang perlu diverifikasi (UC-PRK-29, AB-PRK-35) |
| Kanban per status | Penetapan Jadwal | Kolom draf · diajukan · disahkan | Pola semua turunan `approval.mixin` (sama dengan Tata Kelola) |
| Calendar | Pemakaian | `date_start: tanggal`, warna per ruang | Pemakaian disetujui terlihat per ruang di samping kalender sesi (AB-PRK-01) [USULAN PENULIS] |

**Filter tersimpan utama:** *Terpublikasi* di Sesi = `daftar_sesi(filter)`; *Menunggu keputusan* (`state = diajukan`) di Pemakaian dan Perubahan = `daftar_pengajuan(filter)`; *Perlu verifikasi* (`state = terkirim`, Sesi kelas pengguna) di Jurnal; *Berlaku* di Versi Modul = `daftar_modul_berlaku`; *Substitusi menunggu* di Butir = `daftar_substitusi`.

**Field yang dibutuhkan view tetapi belum ada di DCD:** `labfik.sesi._compute_display_name()` «override» di perluasan `labfik_praktikum` (judul sesi di kalender dan Many2one, mis. "Pemrograman Web A · P3"). Sesi Core tidak punya field `name`. Ditambahkan sebagai catatan; diagram tidak berubah karena method ORM bawaan tidak digambar (bagian 1).

### 11.4 View inti (digambar di DCD)

| # | Kelas view | Halaman | UC kunci | Menunjukkan |
|---|---|---|---|---|
| V1 | `sesi_view_calendar` «calendar» | DCD-1 | UC-PRK-10 | Kalender sesi (pengganti Gantt) |
| V2 | `sesi_view_pivot` «pivot» | DCD-1 | UC-PRK-16 | Rekap pelaksanaan sesi per kelas |
| V3 | `pemakaian_view_kanban` «kanban» | DCD-2 | UC-PRK-07, 08, 09 | Kanban per status (pola semua pengajuan) |
| V4 | `kesiapan_view_form` «form» | DCD-3 | UC-PRK-11, 12 | *Master-detail*: tab butir pemeriksaan, persetujuan substitusi |
| V5 | `jurnal_view_form` «form» | DCD-4 | UC-PRK-13, 29 | Statusbar dan tombol kirim, verifikasi, kembalikan; tab petugas, log book, riwayat |
| V6 | `evaluasi_survei_view_form` «form» | DCD-5 | UC-PRK-23, 24 | *Master-detail*: kesimpulan per aspek, RTL, penilaian efektivitas |

Wireframe dibuat untuk V1–V6 ditambah satu contoh list (Kelas), kanban jurnal, laporan jadwal terpadu (UC-PRK-10), dan laporan status monev (UC-PRK-26). Datanya dibangkitkan [buat_data_wireframe.py](../tools/praktikum/buat_data_wireframe.py) dari model aturan, sehingga angka antarlayar konsisten (25 Nov 2026). Hasilnya di [wireframe-praktikum/](wireframe-praktikum/), addon tiruannya di [prototipe/labfik_wireframe_praktikum/](../prototipe/labfik_wireframe_praktikum/).

Kelas view digambar langsung oleh [design_class.py](../tools/drawio/praktikum/design_class.py) sejak 25 November 2026 (ID `prk-dcdN-v-*`). `validate.py` dengan prefiks `prk-`: **OK**; `cek_tampilan.py`: **0** garis menembus kotak; tidak ada kotak bertumpuk. Kelima halaman dilihat lewat ekspor PNG draw.io desktop, 20 November 2026.

### 11.5 Tata letak ulang (25 November 2026)

Kelima halaman DCD ditata ulang agar relasi terbaca di A4 tegak. Isi model, *field*, dan *method* tidak berubah.

| Halaman | Sebelum | Sesudah |
|---|---|---|
| Semua | Lebar 1.300–2.020 satuan, huruf 11; tercetak sekitar 2,5 pt | Lebar sekitar 1.230–1.300 satuan, huruf 12; tercetak sekitar 4,2 pt; garis hampir semuanya lurus |
| DCD-1 | Garis impor ke periode memutar halaman; dua garis «view» menyilang garis `periode_id` | Tanpa garis silang; filter kalender ditambah *Tidak batal* sesuai layar |
| DCD-2 | Garis «view» menyilang pewarisan perubahan sesi | Tanpa garis silang; `hr.job` di bawah *mixin* |
| DCD-3 | *Mixin* bukti hanya disebut `{inherit: evidence}` | `labfik.evidence.mixin` digambar dengan panah pewarisan |
| DCD-4 | Garis «view» menyilang `kelas_id`; pengaturan tanpa garis | Tanpa garis silang; *mixin* bukti dan pembacaan ambang dari pengaturan digambar |
| DCD-5 | *Mixin* bukti tidak digambar | *Mixin* bukti digambar; tanpa garis silang |

### 11.6 Pemeriksaan relasi dan teknis Odoo (25 November 2026)

| Temuan | Perbaikan |
|---|---|
| `is_ditunda` dan `memenuhi_pkg15`–`pkg18` dipakai sebagai filter (kalender, pivot) tetapi hanya {compute}; Odoo tidak dapat memfilter *field* hitung tanpa `search` | {compute, search} |
| Jurnal draf boleh belum lengkap (AB-PRK-19 diperiksa saat kirim), tetapi multiplisitas `modul_id` 1, `petugas_ids` 1..*, `logbook_ids` 1..* | `modul_id` 0..1, `petugas_ids` *, `logbook_ids` *; kelengkapan dijaga `get_kekurangan()` di `action_kirim()` |
| `penerbit_id` versi modul kosong selama draf | [0..1] |
| Tanda tangan *override* berbeda dengan *hook* di *mixin*: `_sebelum_disetujui()`, `_cek_k1()`–`_cek_k4()` | Disamakan: `_sebelum_disetujui(pengganti)`, `_cek_k1(tanggal)`–`_cek_k4(tanggal)` |
| Status Monev hanya digambar membaca survei | Ditambah dependensi ke `labfik.sesi` (PKG-15–18) dan `labfik.praktikum.penilaian` (PKG-19) |
| Komposisi survei memakai `question_ids`, di Odoo 17 *field* itu hitung; One2many tersimpan adalah `question_and_page_ids` (dicek ke sumber Odoo 17.0) | `question_and_page_ids` |
| AB-PRK-06, 14, 20, 21, 22, 23 belum tampak di DCD | Kode AB ditulis pada *field* atau *method*-nya; 34 AB kini tampak semua |

### 11.7 Audit akhir (25 November 2026)

| Temuan | Perbaikan |
|---|---|
| `labfik.sesi._cek_jam()` merujuk AB-PRK-18, padahal aturan itu tentang jam **aktual** jurnal | Rujukan dihapus di Sesi (tetap di Jurnal) |
| `kesiapan_view_form` tidak memuat `tanggal_kedaluwarsa` dan `alasan_substitusi`, padahal dibutuhkan PKG-17 B2 dan AB-PRK-16 | Ditambahkan (kolom opsional di form) |
| Catatan moderasi (KF-PRK-31) tidak tampak di Penilaian Kelas | Ditulis: `keterangan` (warisan) = catatan moderasi |
| Wireframe form kesiapan dan evaluasi menampilkan ikon hapus dan "Tambahkan baris" (bertentangan dengan AB-PRK-14, 29, 31); judul sesi terpotong di kalender | Kode addon tiruan diperbaiki; screenshot diambil ulang (25 Nov 2026 17.20) |
| A1 tanpa tugas *Lengkapi kolom ruang*; A4 *Ubah status sesi asal* (sesi daring tidak berganti status); S1 dua simpul awal (UML: satu per region); gambar metode tanpa simpul gabungan sebelum *Sprint planning* | Diperbaiki di skrip dan gambar |

### 11.8 Uji kelayakan teknis (25 November 2026)

Addon sekali pakai (bukan implementasi modul, tidak disimpan di repo) dijalankan di image `odoo:17` (Python 3.10) dengan data fiktif. Lima uji, 0 gagal. Yang dibuktikan hanya bahwa mekanisme rancangan didukung Odoo 17 Community.

| Mekanisme rancangan | Hasil |
|---|---|
| Impor jadwal `.xlsx` dan `.csv`, pembangkitan 16 sesi per kelas, cek bentrok | 74 kelas menjadi 1.184 sesi dalam 0,1 detik; satu baris bentrok ditolak |
| Pustaka baca Excel | `openpyxl` **tidak ada** di image; `xlrd` 1.2.0 ada dan sudah disesuaikan oleh addon bawaan `base_import`. Pakai jalur itu, atau CSV tanpa pustaka |
| `is_terpublikasi`, `memenuhi_pkg18` {compute, search} sebagai filter; pencabutan tanpa mengubah `state` | Berjalan |
| Mixin pengesahan dan bukti, `_sql_constraints`, `@api.constrains`, penolakan `unlink()` | Berjalan |
| Jurnal: kirim, kembalikan beralasan, kirim ulang, verifikasi hanya dosen kelas, riwayat, *record rule* per kelas | Berjalan |
| `_inherit = ['survey.survey', 'labfik.criteria.mixin']`, K1–K4, rekap per aspek, *override* `_create_answer()` | Berjalan |
| Survei publik tanpa login | Satu respons, tanpa partner dan tanpa email |
| Laporan PDF QWeb | Berjalan (`wkhtmltopdf` sudah ada di image) |
| API atau layanan luar | Tidak ada yang dipakai |

### 11.9 Audit independen (25 November 2026, malam)

Peninjau kedua membaca naskah tanpa konteks; setiap temuannya diverifikasi ke naskah, instrumen, dan wawancara sebelum diubah.

| Temuan | Perbaikan |
|---|---|
| **Anonimitas bocor**: `survey._create_answer()` Odoo 17 mengisi `partner_id`, `email`, `nickname`, dan `create_uid` bila responden sedang *login*; dosen dan asisten punya akun. Dibuktikan di Odoo 17 (nama dan email tersimpan) | `_create_answer()` menolak pengguna yang tidak publik; diuji ulang: respons saat *login* 0, respons publik tanpa identitas, `create_uid` dan penulis pesan = pengguna publik |
| `periode_id` 1 pada `survey.survey` membuat survei Odoo lain wajib berperiode | `periode_id` 0..1; diwajibkan di form lab dan `action_tetapkan()`; *override* hanya berlaku bila `periode_id` terisi |
| `survey.survey` tanpa penjaga hapus (AB-PRK-31) | `unlink()` «override»: hanya draf |
| `dosen_ids` 1..* di Kelas tidak sesuai kontrak Core (Many2many tanpa wajib), sehingga kelas tanpa dosen membuat jurnal tidak bisa diverifikasi | `[*]`; kelengkapan dijaga AB-PRK-05 |
| Impor ulang setelah jadwal dicabut dapat menghapus sesi yang sudah diperiksa atau dipindah | AB-PRK-04 diperketat; S1 *hapus [… ∧ sesi belum dirujuk]* |
| Perubahan atas sesi yang jurnalnya sudah ada membuat jurnal terkatung | AB-PRK-12: tanpa jurnal |
| A3 tidak menggambar cabang pengisi dosen kelas; S2 *tolak* tanpa wewenang; S3 tanpa syarat ada respons | Diperbaiki |
| Tombol *Nilai Efektivitas* tampil sebelum survei berikutnya dievaluasi | `invisible`; screenshot 08 diambil ulang |

Tidak diubah: verifikasi oleh koordinator (P11) tidak ditambahkan karena laboran dapat memperbarui dosen kelas (KF-PRK-01); rekaman konflik tetap dari penolakan dan sesi yang dipindah, karena bentrok yang dicegah saat pengajuan tidak pernah menjadi konflik jadwal.

### 11.10 Audit independen kedua (25 November 2026, malam)

Setiap temuan diverifikasi sebelum diubah (kode Odoo 17.0, naskah, instrumen, wawancara).

| Temuan | Perbaikan |
|---|---|
| **KaLab tidak bisa menyimpan pengaturan**: `res.config.settings.execute()` menolak selain admin Odoo | `labfik.praktikum.pengaturan`, satu rekaman, tulis hanya grup KaLab |
| **Kelas susulan menggugurkan C1**: jadwal dicabut lalu disahkan ulang mengganti tanggal publikasi semua sesi | `tanggal_publikasi` Sesi {compute} = pengesahan pertama sejak sesi itu ada (AB-PRK-06); diuji di BB-07 |
| Perubahan disetujui saat jurnal sudah terkirim | AB-PRK-12 diperiksa dua kali; ditulis juga di naskah |
| Isi modul terbit dan survei ditetapkan masih bisa diubah | `write()` «override» (AB-PRK-08, 26) |
| Status Monev tanpa tempat memilih periode dan tanggal acuan | TransientModel dengan `action_lihat()`, `action_terbitkan_bukti()` |
| Dasar AB-PRK-10 salah rujuk (P3, P12 tidak menyebut KaLab) | P19; KaLab untuk sementara |
| S3 tanpa syarat populasi | Ditambahkan |

Tidak diubah: KF-PRK-46 tetap Inti (alurnya terputus bila sesi tetap terbaca ditunda; definisi Inti di 2.2.2 disamakan dengan brief). KF-PRK-07 tetap KaLab (UC-02 Tata Kelola, Pengelola Lab).
