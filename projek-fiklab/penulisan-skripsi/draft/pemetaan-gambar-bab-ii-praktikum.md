# Pemetaan Gambar Bab II Praktikum ke Berkas Drive

24 November 2026 · Herrens · PKG-15–20
**Status: DRAF.** Bahan kerja, tidak masuk naskah. *Conceptual model* (cm1–cm4) tidak lagi dipakai di naskah karena struktur disamakan dengan proposal Febriyan; berkasnya tetap di Drive dan repo sebagai bahan kerja. Menggantikan pemetaan 20 November 2026 (riwayat git).

Folder Drive: [Gambar Bab II Praktikum (sumber sisipan)](https://drive.google.com/drive/folders/1PoQE4jAIcpxbBLsfxjvg170zB7K3VVgS). Folder ini dapat dibaca siapa pun yang memiliki tautan (pengaturan Herrens), karena Google Docs API hanya dapat menyisipkan gambar dari URL yang dapat diakses.

Gambar diagram diekspor ulang 24 November 2026 dari berkas `.drawio` di *working tree* (draw.io desktop 32.6.10, `-x -f png -s 2 -b 10`, indeks halaman mulai 1), lalu diunggah sebagai berkas baru berakhiran `-v3`. Alasannya: sebagian gambar di tab lama masih versi 18 November (act2, act4, act5, sm2, sm3, uc1), dan rasio DCD-1 di Drive (sekitar 3,0) berbeda dengan sumber terbaru (sekitar 2,3) yang sudah memuat kelas view. Berkas `-v1`/`-v2` lama tidak dihapus. Screenshot antarmuka diperkecil menjadi lebar 2.000 piksel sebelum diunggah.

Penomoran di bawah mengikuti penyelarasan dengan proposal Febriyan ([penyelarasan-febriyan-praktikum.md](penyelarasan-febriyan-praktikum.md)): Gambar 2.1 dan 2.2 baru (`-v4`), Gambar 2.19, 2.20, dan 2.25 dipotong dari atas (`-v5`), dan Gambar 2.3–2.9 (activity serta state machine sesi dan pengajuan) diekspor ulang (`-v5`) setelah label yang bertumpuk atau menutupi panah diperbaiki di `activity_state.py`. Gambar 2.11–2.14 dan 2.16–2.18 diekspor ulang (`-v6`, 25 November 2026) setelah label dan garis yang bertumpuk diperbaiki di `use_case.py`, `design_class.py`, dan `tambah_kelas_view.py`. Berkas `wf-01-list-kelas` versi pertama salah potong dan tidak dipakai. Tiga Google Docs salah unggah sudah dipindahkan ke Sampah Drive (25 November 2026).

Gambar 2.1–2.6, 2.8, 2.9, 2.11, 2.12, dan 2.14–2.18 diganti `-v8` (25 November 2026) setelah garis bertindih, garis silang, dan label yang menutup kotak diperbaiki; DCD ditata ulang ([design-class-praktikum.md](../../rancangan/design-class-praktikum.md) 11.5). Pemeriksaan kedua hari itu menggantinya lagi dengan `-v9` (act1–5, sm1, uc1–3, dcd1–5). `tambah_kelas_view.py` sudah dilebur ke `design_class.py`.

| Gambar | Judul | Sumber | Berkas Drive |
|---|---|---|---|
| 2.1 | Diagram Package Addon Modul Pelaksanaan Praktikum | `package-praktikum.drawio hlm. 1` | [pkg1-v8.png](https://drive.google.com/file/d/1LEyHIeiT5mVZWUkknqLny4avOYseW9ve/view) |
| 2.2 | Metode Pengembangan Water-Scrum-Fall | `metode-praktikum.drawio hlm. 1` | [metode1-v10.png](https://drive.google.com/file/d/1aLErfKdO66CleYza7srY_hFWYZgsoEUk/view) |
| 2.3 | Activity Diagram Persiapan Jadwal dan Modul | `activity-state-praktikum.drawio hlm. 1` | [act1-v15.png](https://drive.google.com/file/d/1O8g_LoEtTxXGyfeGBtcADe1fVo29vWFx/view) |
| 2.4 | Activity Diagram Pemakaian Laboratorium | `activity-state-praktikum.drawio hlm. 2` | [act2-v9.png](https://drive.google.com/file/d/1YBbdmVJDlCnoJKZT2E8IJMdIpQ8akzcf/view) |
| 2.5 | Activity Diagram Pelaksanaan Sesi | `activity-state-praktikum.drawio hlm. 3` | [act3-v12.png](https://drive.google.com/file/d/1fHOuO4-Vgsazx0nz7iFWl6xUrGATkNOi/view) |
| 2.6 | Activity Diagram Perubahan Sesi | `activity-state-praktikum.drawio hlm. 4` | [act4-v10.png](https://drive.google.com/file/d/1PudMljcPoARvc6lkWSOzcx8AVO90X4vS/view) |
| 2.7 | Activity Diagram Survei Kepuasan | `activity-state-praktikum.drawio hlm. 5` | [act5-v9.png](https://drive.google.com/file/d/1dMJ0ue8-G8A1RuIY8vkRSV7nldVsQy6N/view) |
| 2.8 | State Machine Diagram Sesi | `activity-state-praktikum.drawio hlm. 6` | [sm1-v12.png](https://drive.google.com/file/d/14PtRVz6X1oSmqHlTq3tXarSZjXtOHLcD/view) |
| 2.9 | State Machine Diagram Pengajuan | `activity-state-praktikum.drawio hlm. 7` | [sm2-v12.png](https://drive.google.com/file/d/1qC3qPkDh16eS3q0isgPNcRAE_6198qQZ/view) |
| 2.10 | State Machine Diagram Survei Kepuasan | `activity-state-praktikum.drawio hlm. 8` | [sm3-v13.png](https://drive.google.com/file/d/1AcHMlSal5o-2er8zPILag33S17q1miz3/view) |
| 2.11 | Use Case Diagram Jadwal, Modul, dan Pemakaian Laboratorium | `use-case-praktikum.drawio hlm. 1` | [uc1-v9.png](https://drive.google.com/file/d/1eVOQTCj6xtEU9_p97aGS9lFCss10LkH_/view) |
| 2.12 | Use Case Diagram Kesiapan dan Pelaksanaan Sesi | `use-case-praktikum.drawio hlm. 2` | [uc2-v9.png](https://drive.google.com/file/d/1JcUNSpnTKPLvZ0MdZ4TErP3_ImskzmEu/view) |
| 2.13 | Use Case Diagram Penilaian, Kepuasan, dan Status Monev | `use-case-praktikum.drawio hlm. 3` | [uc3-v9.png](https://drive.google.com/file/d/1qXwEfUMxSmSyPmGsf-17iTuEQ4JvwPVf/view) |
| 2.14 | Design Class Diagram Mixin dan Pengajuan | `class-praktikum.drawio hlm. 2` | [dcd2-v9.png](https://drive.google.com/file/d/1aiTYcx1ROgYN7FnbTqQT3LcDlJl2b5lt/view) |
| 2.15 | Design Class Diagram Jadwal dan Sesi | `class-praktikum.drawio hlm. 1` | [dcd1-v13.png](https://drive.google.com/file/d/1MizEXhdi6RDp4XmAxbqSoHX4hZD9sk6a/view) |
| 2.16 | Design Class Diagram Versi Modul dan Kesiapan | `class-praktikum.drawio hlm. 3` | [dcd3-v13.png](https://drive.google.com/file/d/1yUPyDLBfrZZErRJdJoBiOUAxMETO-uhS/view) |
| 2.17 | Design Class Diagram Jurnal, Penilaian, dan Pengaturan | `class-praktikum.drawio hlm. 4` | [dcd4-v13.png](https://drive.google.com/file/d/1udYKaG_Aga298tCVg9tczlQUkhsUR2Ef/view) |
| 2.18 | Design Class Diagram Survei dan Status Monev | `class-praktikum.drawio hlm. 5` | [dcd5-v13.png](https://drive.google.com/file/d/1VwODqn8B2G_q4MIv6t2GvArAMuHRgaiT/view) |
| 2.19 | Tampilan Daftar Kelas | `wireframe-praktikum/01-list-kelas.png` (dipotong) | [wf-01-list-kelas-v11.png](https://drive.google.com/file/d/1JfN2H0Xtd4SqxaqPUThdUP_Cun0x-PqB/view) |
| 2.20 | Tampilan Kanban Pemakaian Laboratorium | `wireframe-praktikum/04-kanban-pemakaian-lab.png` (dipotong) | [wf-04-kanban-pemakaian-lab-v11.png](https://drive.google.com/file/d/1aTiKMwbkYA2I3oHsAthtH4ukOfwKw0OX/view) |
| 2.21 | Tampilan Form Pemeriksaan Kesiapan | `wireframe-praktikum/05-form-kesiapan.png` (dipotong) | [wf-05-form-kesiapan-v11.png](https://drive.google.com/file/d/1yEnEUr7fzCBs6nkNbdFve8Xvl-07khDn/view) |
| 2.22 | Tampilan Form Jurnal Sesi | `wireframe-praktikum/07-form-jurnal.png` (dipotong) | [wf-07-form-jurnal-v11.png](https://drive.google.com/file/d/1btKC_2DZGvzL0aWJHYD6bzbGPNJ_Ifu7/view) |
| 2.23 | Tampilan Form Evaluasi Survei | `wireframe-praktikum/08-form-evaluasi-survei.png` (dipotong) | [wf-08-form-evaluasi-survei-v12.png](https://drive.google.com/file/d/1MKq03KT51vRqKIKuKGxriLnZORPDmL8E/view) |
| 2.24 | Tampilan Kalender Sesi | `wireframe-praktikum/02-kalender-sesi.png` | [wf-02-kalender-sesi-v11.png](https://drive.google.com/file/d/1c_lNt7LY-G00X5nLJqSD1Qx9Lep8weuN/view) |
| 2.25 | Tampilan Pivot Laporan Pelaksanaan | `wireframe-praktikum/03-pivot-pelaksanaan.png` (dipotong) | [wf-03-pivot-pelaksanaan-v11.png](https://drive.google.com/file/d/1y7kcFyt0ojP1BvtxtvQJU0uEFhuPNgpr/view) |
| 2.26 | Tampilan Laporan Jadwal Terpadu | `wireframe-praktikum/10-laporan-jadwal-terpadu.png` (dipotong) | [wf-10-laporan-jadwal-terpadu-v7.png](https://drive.google.com/file/d/1OwIEM0_PHx-CXuH3ByQhRud1IbwQ_mqh/view) |
| 2.27 | Tampilan Laporan Status Monev | `wireframe-praktikum/09-laporan-status-monev.png` (dipotong) | [wf-09-laporan-status-monev-v14.png](https://drive.google.com/file/d/1yFpCyd1wIQRgQvLaRDtnaOklXnL0Zv6D/view) |

## Screenshot antarmuka

**Diambil ulang 25 November 2026** (`-v7`): data rekaan dibangkitkan [buat_data_wireframe.py](../../tools/praktikum/buat_data_wireframe.py) dari model aturan, sehingga status dan angka antarlayar mengikuti AB-PRK. Diagram 2.5, 2.15, 2.16, dan 2.18 juga diganti `-v7`.

Sembilan screenshot di `rancangan/wireframe-praktikum/` diperiksa satu per satu pada 24 November 2026. Semuanya tampilan Odoo 17 Community dari addon prototipe `labfik_wireframe_praktikum` dengan data fiktif (nama dicek tidak ada di daftar dosen FIK), tanpa OpenEduCat, dan sesuai DCD terbaru (status jurnal Draf · Terkirim · Diverifikasi, tombol Verifikasi/Kembalikan, PKG-19 per kelas tanpa nilai individu). Di naskah disebut sebagai rancangan antarmuka, bukan implementasi.

| Berkas | Status | Dipakai |
|---|---|---|
| 01-list-kelas.png | VALID | Gambar 2.19 |
| 02-kalender-sesi.png | VALID | Gambar 2.24 |
| 03-pivot-pelaksanaan.png | VALID | Gambar 2.25 |
| 04-kanban-pemakaian-lab.png | VALID | Gambar 2.20 |
| 05-form-kesiapan.png | VALID | Gambar 2.21 |
| 06-kanban-jurnal.png | VALID | Tidak (pola kanban sudah diwakili Gambar 2.20) |
| 07-form-jurnal.png | VALID | Gambar 2.22 |
| 08-form-evaluasi-survei.png | VALID | Gambar 2.23 |
| 09-laporan-status-monev.png | VALID | Gambar 2.27 |
| 10-laporan-jadwal-terpadu.png | VALID | Gambar 2.26 |

Gambar 2.3 diganti `act1-v15` (22 Desember 2026) setelah audit fakta: lajur "Tim Jadwal Fakultas" menjadi "Prodi/Akademik" dan tugas "Sampaikan bentrok ke fakultas" menjadi "Klarifikasi bentrok dengan prodi", mengikuti wawancara P2.
