# Matriks Model × Jenis View Modul Pelaksanaan Praktikum

20 November 2026 · Herrens · PKG-15, 16, 17, 18, 19, 20

**Status: DIGANTIKAN** (20 November 2026) oleh [design-class-praktikum.md](design-class-praktikum.md) bagian 11 (lapisan antarmuka), yang menambah kanban per status sesuai arahan Pak Widi 19 November 2026. File ini hanya arsip versi pertama.

**Status lama: DRAF.** Bahan kerja (turunan langkah 10, design class diagram). Bisa dipakai sebagai bahan 2.3 bila pembimbing meminta rancangan antarmuka.

Sumber: daftar model di [design-class-praktikum.md](design-class-praktikum.md) bagian 2, *use case* di [use-case-praktikum.md](use-case-praktikum.md), grup akses di design class bagian 7.

## 1. Aturan pemilihan view

- **Sweet spot:** setiap model transaksi cukup memakai list + form + search. View lain hanya dirancang bila ada *use case* atau kriteria instrumen yang membutuhkannya.
- Model anak (One2many) **tidak** punya menu sendiri. Model anak ditampilkan sebagai tabel di dalam form induknya.
- Model bawaan Odoo (`survey.*`, `res.config.settings`) memakai view bawaan yang diperluas dengan `inherit_id`, bukan view baru.
- *Use case* «report» memakai view baca (calendar/pivot) atau laporan QWeb, bukan model baru.
- **Kanban** dan **graph** tidak dirancang. Tidak ada kriteria yang gagal tanpa kedua view itu, jadi keduanya dicatat sebagai saran pengembangan.

Keterangan: ● dirancang · ◐ perluasan view bawaan (`inherit_id`) · ▣ ditampilkan di dalam form induk · — tidak dirancang.

## 2. Matriks

| Model | List | Form | Search | Calendar | Pivot | QWeb | Use case | Keterangan |
|---|---|---|---|---|---|---|---|---|
| `labfik.mata.kuliah` [M] | ● | ● | ● | — | — | — | UC-PRK-01 | Master Core; filter prodi/semester; arsip (`active`) |
| `labfik.kelas` [M] | ● | ● | ● | — | — | — | UC-PRK-02 | Master Core; kelompokkan per MK dan periode |
| `labfik.sesi` [T] | ● | ● | ● | ● | ● | — | UC-PRK-03, 10, 16 | Calendar per ruang = jadwal terpadu (UC-PRK-10, PKG-15 C2). Pivot status sesi per kelas = laporan pelaksanaan (UC-PRK-16, PKG-18) |
| `labfik.praktikum.jadwal` [T] | ● | ● | ● | — | — | — | UC-PRK-04 | Form memuat tombol pengesahan dari `approval.mixin` dan berkas bertanda tangan |
| `labfik.praktikum.impor.jadwal` (+ `.baris`) wizard | — | ● | — | — | — | — | UC-PRK-03 | Form wizard: unggah berkas → pratinjau baris ▣ → bangkitkan sesi |
| `labfik.praktikum.pemakaian` [T] | ● | ● | ● | ● | — | — | UC-PRK-07, 08, 09 | Calendar per ruang agar pemakaian terlihat berdampingan dengan sesi (AB-PRK-01) [USULAN PENULIS] |
| `labfik.praktikum.perubahan` [T] | ● | ● | ● | — | — | — | UC-PRK-14, 15, 09 | Filter "menunggu keputusan" untuk KaLab |
| `labfik.praktikum.modul` [T] | ● | ● | ● | — | — | — | UC-PRK-05, 06 | Filter bawaan "berlaku" untuk Petugas Praktikum (UC-PRK-06) |
| `labfik.praktikum.modul.software`, `.modul.bahan` | ▣ | ▣ | — | — | — | — | UC-PRK-05 | Tab di form versi modul |
| `labfik.praktikum.kesiapan` [T] | ● | ● | ● | — | — | — | UC-PRK-11, 12 | Peringatan `alat_tidak_tersedia_ids` tampil di form |
| `labfik.praktikum.kesiapan.butir` | ▣ | ▣ | — | — | — | — | UC-PRK-11, 12 | Kolom tampil per `kategori`; tombol setujui substitusi untuk Dosen |
| `labfik.praktikum.jurnal` [T] | ● | ● | ● | — | — | — | UC-PRK-13, 29 | Tombol kirim, verifikasi, kembalikan sesuai `state` dan grup |
| `labfik.praktikum.jurnal.petugas`, `.jurnal.logbook` | ▣ | ▣ | — | — | — | — | UC-PRK-13 | Tab presensi petugas dan log book |
| `labfik.praktikum.jurnal.riwayat` | ▣ | — | — | — | — | — | UC-PRK-13, 29 | Tab riwayat, baca saja |
| `labfik.praktikum.penilaian` [T] | ● | ● | ● | — | — | — | UC-PRK-17 | Tautan LeADS, rubrik, rekap kelengkapan (O); tanpa nilai individu |
| `res.config.settings` (perluasan) | — | ◐ | — | — | — | — | UC-PRK-28 | Bagian "Praktikum" di halaman Pengaturan |
| `survey.survey` (perluasan) | ◐ | ◐ | ◐ | — | — | — | UC-PRK-19, 20, 21 | Tambah field periode, status lab, kriteria K1–K4 |
| `survey.question` (perluasan) | ▣ | ◐ | — | — | — | — | UC-PRK-19 | Field aspek layanan |
| `survey.user_input`, `.line` | ◐ | ◐ | — | — | — | — | UC-PRK-22, 25 | Pengisian lewat halaman survei bawaan. Laporan survei (UC-PRK-25) memakai halaman hasil bawaan modul `survey` |
| `labfik.praktikum.evaluasi.survei` [T] | ● | ● | ● | — | — | — | UC-PRK-23, 24 | Kesimpulan dan RTL ▣ di form |
| `labfik.praktikum.evaluasi.kesimpulan`, `.evaluasi.rtl` | ▣ | ▣ | — | — | — | — | UC-PRK-23, 24 | Kolom penilaian efektivitas di RTL |
| `labfik.praktikum.monev` [R] | — | — | — | — | — | ● | UC-PRK-26, 27 | AbstractModel tanpa tabel. Status monev = laporan QWeb HTML (UC-PRK-26); laporan bukti = QWeb PDF (UC-PRK-27) [USULAN PENULIS] |

## 3. Ringkasan

| Jenis view | Jumlah model |
|---|---|
| List (berdiri sendiri) | 13 (11 baru, 2 perluasan) |
| Form | 16 (12 baru termasuk wizard, 4 perluasan) |
| Search | 12 (11 baru, 1 perluasan) |
| Calendar | 2 (`labfik.sesi`, `labfik.praktikum.pemakaian`) |
| Pivot | 1 (`labfik.sesi`) |
| Laporan QWeb | 1 model, 2 laporan (`labfik.praktikum.monev`) |
| Ditampilkan di dalam form induk | 8 model anak |
| Kanban, graph | 0 (tidak dirancang) |

Setiap *use case* UC-PRK-01 sampai UC-PRK-29 (kecuali nomor 18 yang dihapus) punya minimal satu view.

## 4. Isu terbuka

- Jadwal terpadu (PKG-15 C2) di sini memakai dua calendar terpisah (sesi dan pemakaian) yang sama-sama difilter per ruang. Menggabungkan keduanya dalam satu calendar perlu model laporan SQL (`_auto = False`), yang menambah model baru. Ini belum diputuskan **[KONFIRMASI pembimbing]**.
- Status monev sebagai laporan QWeb HTML adalah pilihan paling sederhana. Bila pembimbing meminta tampilan *dashboard*, pilihan berikutnya adalah TransientModel form, yang berarti menambah satu model ke DCD **[USULAN PENULIS]**.
