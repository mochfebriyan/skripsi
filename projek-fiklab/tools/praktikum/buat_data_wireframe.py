"""Buat data rekaan wireframe Praktikum (data_sesi.xml, data_transaksi.xml, data_survei.xml) dari model aturan.

Data dijalankan lewat logika_praktikum.py, sehingga status sesi, jurnal, pengajuan, dan angka laporan status monev
di screenshot pasti sesuai aturan AB-PRK. Semua nama orang FIKTIF.

    python3 projek-fiklab/tools/praktikum/buat_data_wireframe.py
"""
import sys
from datetime import date, datetime, timedelta
from pathlib import Path
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).parent))
from logika_praktikum import *  # noqa: E402,F403

OUT = Path(__file__).parents[2] / "prototipe/labfik_wireframe_praktikum/data"
MULAI, AKHIR, ACUAN = date(2027, 9, 6), date(2028, 1, 14), date(2027, 9, 24)
RUANG = {"r301": 40, "r302": 30, "r303": 36}
NAMA = {"mk_web": "Pemrograman Web", "mk_jar": "Jaringan Komputer", "mk_bd": "Basis Data", "mk_ui": "Desain UI/UX"}
# id, mk, nama, mahasiswa, dosen, koordinator, asisten, hari ke-, mulai, ruang, laboran
KELAS = [("web_a", "mk_web", "A", 38, ("e_d1",), "e_d1", "e_as1", 0, 8, "r301", "e_lab1"),
         ("web_b", "mk_web", "B", 36, ("e_d1", "e_d2"), "e_d1", "e_as1", 1, 8, "r301", "e_lab1"),
         ("jar_a", "mk_jar", "A", 28, ("e_d3",), "e_d3", "e_as2", 0, 13, "r302", "e_lab1"),
         ("bd_a", "mk_bd", "A", 34, ("e_d4",), "e_d4", "e_as3", 2, 10, "r303", "e_lab2"),
         ("bd_b", "mk_bd", "B", 35, ("e_d4",), "e_d4", "e_as3", 3, 10, "r303", "e_lab2"),
         ("ui_a", "mk_ui", "A", 32, ("e_d2",), "e_d2", "e_as2", 4, 8, "r303", "e_lab2")]
TOPIK = {"mk_web": ["Pengenalan HTML dan CSS", "Tata letak dengan Flexbox", "JavaScript dasar dan DOM"],
         "mk_jar": ["Pengenalan perangkat jaringan", "Crimping kabel UTP straight dan cross", "Pengalamatan IPv4 dan subnetting"],
         "mk_bd": ["Pengenalan DBMS", "Perintah DDL", "Perintah DML"],
         "mk_ui": ["Prinsip desain antarmuka", "Wireframe", "Prototipe interaktif"]}
HADIR = {"web_a": [36, 37, 36], "web_b": [34, 35, 34], "jar_a": [27, 26, 27], "bd_a": [32, 33, 32], "bd_b": [33, 34, 33],
         "ui_a": [30, 31, 30]}
PC = {"r301": 39, "r302": 29, "r303": 36}
LAMBAT_PERIKSA = {("bd_b", 1), ("ui_a", 2)}
NOLOG = {"mail_create_nolog": True}

p = Praktikum(MULAI, AKHIR, RUANG, kalab="e_kalab")
kel, info = {}, {}
for kid, mk, n, mhs, dosen, koor, asis, hari, mulai, ruang, lab in KELAS:
    kel[kid] = Kelas(kid, mk, mhs, dosen, koor, (asis,))
    info[kid] = (asis, lab)
_, warn = p.impor([(kel[k[0]], MULAI + timedelta(k[7]), k[8], k[8] + 2.5, k[9]) for k in KELAS])
assert not warn
for mk in NAMA:
    bahan = {2: {"UTP": 2, "RJ45": 4}, 4: {"UTP": 2, "KEY": 1}} if mk == "mk_jar" else {}
    sw = (("gns", False), ("win", True)) if mk == "mk_jar" else ()
    p.terbitkan(Modul(mk, "2", software=sw, bahan=bahan), next(k.koordinator for k in kel.values() if k.mk == mk), date(2027, 8, 30))
p.ajukan_jadwal()
p.sahkan_jadwal(date(2027, 9, 1))


def sesi(kid, i):
    return next(s for s in p.sesi if s.kelas is kel[kid] and s.ke == i and s.asal is None)


xid = {s: f"s_{s.kelas.nama}_{s.ke}" for s in p.sesi}

# ---------------------------------------------------------------- pengajuan
aju = []


def pakai(i, ruang, tgl, m, s, n, unit, orang, perlu_, ajukan):
    x = p.ajukan_pemakaian("e_lab1", ruang, tgl, m, s, n)
    aju.append((i, x, unit, orang, perlu_, ajukan))
    return x


p1 = pakai("pm1", "r302", date(2027, 9, 8), 13, 16, 25, "HIMA Informatika", "Fajar Ramadhan", "Pelatihan konfigurasi router", "2027-09-01")
p3 = pakai("pm3", "r303", date(2027, 9, 15), 13, 15, 12, "Prodi Sistem Informasi", "Hadi Kurniawan", "Uji coba aplikasi penelitian dosen", "2027-09-06")
p4 = pakai("pm4", "r303", date(2027, 9, 15), 14, 16, 30, "UKM Multimedia", "Siska Amelia", "Workshop desain web", "2027-09-07")
p7 = pakai("pm7", "r301", date(2027, 9, 16), 15, 17, 15, "Lab FIK", "Nadia Putri", "Rapat koordinasi asisten", "2027-09-08")
p2 = pakai("pm2", "r301", date(2027, 10, 2), 8, 12, 45, "BEM FIK", "Lina Marlina", "Lomba pemrograman internal", "2027-09-22")
p5 = pakai("pm5", "r302", date(2027, 10, 9), 9, 12, 28, "Prodi Informatika", "Rudi Hermawan", "Ujian sertifikasi jaringan", "2027-09-23")
p6 = pakai("pm6", "r303", date(2027, 9, 29), 13, 16, 20, "Fakultas", "Wati Susanti", "Pelatihan basis data untuk staf", "2027-09-23")
p.putuskan(p1, "e_kalab", True)
p.putuskan(p3, "e_kalab", True)
try:
    p.putuskan(p4, "e_kalab", True)      # menjadi bentrok karena pm3 disetujui lebih dulu
    raise SystemExit("pm4 seharusnya bentrok")
except Tolak as e:
    assert e.args[0] == "AB-PRK-01"
p.putuskan(p4, "e_kalab", False, "Bentrok dengan pemakaian Prodi Sistem Informasi di R-303 yang sudah disetujui.", True)
p.tarik(p7, "e_lab1")
ub1 = p.ajukan_perubahan("e_d3", sesi("jar_a", 2), "pindah", (date(2027, 9, 18), 9, 11.5, "r302"))
p.putuskan(ub1, "e_kalab", True)
xid[ub1.pengganti] = "s_jar_a_2g"
ub2 = p.ajukan_perubahan("e_d2", sesi("ui_a", 4), "daring")

# ---------------------------------------------------------------- kesiapan dan jurnal sampai tanggal acuan
jalan = sorted([s for s in p.sesi if s.tgl <= ACUAN and s.state == "terjadwal"], key=lambda s: (s.tgl, s.mulai))
for s in jalan:
    b = p.form_kesiapan(s)
    for x in b:
        x.hasil, x.berfungsi, x.lisensi, x.tersedia = "baik", PC[s.ruang], True, x.butuh
    lambat = (s.kelas.nama, s.ke) in LAMBAT_PERIKSA
    p.catat_kesiapan(s, s.waktu_mulai + timedelta(minutes=15 if lambat else -60), b, "siap")
    kid = s.kelas.nama
    asis, lab = info[kid]
    j = Jurnal(s, s.mulai + (0.25 if kid == "web_a" and s.ke == 3 else 0), s.selesai, p.berlaku(s.kelas.mk, s.tgl),
               TOPIK[s.kelas.mk][s.ke - 1], HADIR[kid][s.ke - 1],
               ((s.kelas.dosen[0], "dosen"), (lab, "laboran"), (asis, "asisten")), 1)
    p.buat_jurnal(j, asis)
    if s.ke == 3 and kid in ("bd_b", "ui_a"):
        continue
    tgl = s.tgl + timedelta(8 if kid == "jar_a" and s.ke == 1 else 0)
    p.kirim(j, asis, tgl)
    if s.ke < 3:
        p.verifikasi(j, s.kelas.dosen[0])
ms = sesi("jar_a", 4)                      # pemeriksaan yang sedang berjalan: substitusi menunggu, keputusan kosong
bk = p.form_kesiapan(ms)
for x in bk:
    x.hasil, x.berfungsi, x.lisensi, x.tersedia = "baik", PC[ms.ruang], True, x.butuh
bk[3].hasil = "diperbaiki"
bk[-1].hasil, bk[-1].tersedia, bk[-1].pengganti, bk[-1].alasan = "bermasalah", 18, "RJ45", "Keystone kurang 10 buah"
p.catat_kesiapan(ms, datetime(2027, 9, 27, 9, 30), bk)

# ---------------------------------------------------------------- survei
v0 = Survei(1, set(ASPEK), populasi=410, target=60, buka=date(2027, 6, 14), tutup=date(2027, 6, 28))
p.tetapkan_survei(v0, "e_kalab", date(2027, 6, 7))
v0.respons = 295
v0.kesimpulan = set(ASPEK)
v0.rtl = [dict(aspek="alat"), dict(aspek="layanan"), dict(aspek="pengalaman_belajar")]
v1 = Survei(2, set(ASPEK), populasi=203, target=60, buka=date(2027, 12, 13), tutup=date(2027, 12, 27))
p.tetapkan_survei(v1, "e_kalab", date(2027, 9, 20))

# ---------------------------------------------------------------- tulis XML
HEAD = ('<?xml version="1.0" encoding="utf-8"?>\n<!-- Dibuat buat_data_wireframe.py. Data rekaan untuk wireframe; '
        'semua nama orang FIKTIF. -->\n<odoo>\n')


def utc(d):
    return (d - timedelta(hours=7)).strftime("%Y-%m-%d %H:%M:%S")


def jam(d, h):
    return utc(datetime.combine(d, datetime.min.time()) + timedelta(hours=h))


def rec(i, model, nolog=False, **f):
    b = ""
    for k, v in f.items():
        if v is None:
            continue
        if isinstance(v, bool):
            b += f'<field name="{k}" eval="{v}"/>'
        elif k.endswith("_id"):
            b += f'<field name="{k}" ref="{v}"/>'
        else:
            b += f'<field name="{k}">{escape(str(v))}</field>'
    ctx = ' context="{\'mail_create_nolog\': True}"' if nolog else ""
    return f'    <record id="{i}" model="{model}"{ctx}>{b}</record>\n'


o = HEAD
for s in sorted(p.sesi, key=lambda s: (s.asal is not None)):
    o += rec(xid[s], "labfik.sesi", kelas_id="k_" + s.kelas.nama, pertemuan_ke=s.ke, jenis_pertemuan=s.jenis, moda=s.moda,
             tanggal=s.tgl, jam_mulai=s.mulai, jam_selesai=s.selesai, ruang_id=s.ruang, state=s.state,
             sesi_asal_id=xid[s.asal] if s.asal else None, is_diganti=p.pengganti(s) is not None, is_ditunda=p.ditunda(s),
             memenuhi_pkg18=s.state == "terlaksana" and not p.cek18(s))
(OUT / "data_sesi.xml").write_text(o + "</odoo>\n")

o = HEAD
PRE = "labfik.praktikum."
for i, x, unit, orang, kep, tg in aju:
    putus = {"pm1": "2027-09-03 03:00:00", "pm3": "2027-09-09 03:00:00", "pm4": "2027-09-09 03:10:00"}.get(i)
    o += rec(i, PRE + "pemakaian", True, ruang_id=x.ruang, tanggal=x.tgl, jam_mulai=x.mulai, jam_selesai=x.selesai, keperluan=kep,
             unit_pemohon=unit, nama_pemohon=orang, jumlah_peserta=x.peserta, state=x.state, pengaju_id=x.pengaju,
             tanggal_ajukan=tg + " 02:00:00", pemutus_id="e_kalab" if putus else None, tanggal_putus=putus,
             alasan_tolak=x.alasan_tolak or None, karena_bentrok=x.karena_bentrok,
             tanggal_tarik="2027-09-10 02:00:00" if x.state == "ditarik" else None)
o += rec("pb1", PRE + "perubahan", True, sesi_id="s_jar_a_2", jenis="pindah", alasan="Dosen kelas mengikuti kegiatan fakultas.",
         usulan_tanggal=ub1.tgl, usulan_jam_mulai=ub1.mulai, usulan_jam_selesai=ub1.selesai, usulan_ruang_id=ub1.ruang,
         state=ub1.state, pengaju_id="e_d3", tanggal_ajukan="2027-09-08 02:00:00", pemutus_id="e_kalab",
         tanggal_putus="2027-09-10 02:00:00")
o += rec("pb2", PRE + "perubahan", True, sesi_id="s_ui_a_4", jenis="daring", alasan="Ruang dipakai ujian sertifikasi.",
         state=ub2.state, pengaju_id="e_d2", tanggal_ajukan="2027-09-22 02:00:00")
for s, k in p.kesiapan.items():
    kid = s.kelas.nama
    f = dict(sesi_id=xid[s], waktu_periksa=utc(k.waktu), tanggal=k.waktu.date(), pelapor_id=info[kid][1], keputusan=k.keputusan,
             tepat_waktu=k.waktu < s.waktu_mulai, jumlah_pc_tersedia=PC[s.ruang])
    if s is ms:
        f.update(alat_tidak_tersedia="1 PC (R-302 meja 05) sedang diperbaiki")
    o += rec("ks_" + xid[s][2:], PRE + "kesiapan", True, **f)
KET = {"stasiun_kerja": "PC meja 05 tidak dipakai", "jaringan": "Switch dan akses internet normal",
       "proyektor_audio": "Kabel HDMI diganti sebelum sesi", "UTP": "", "KEY": "Stok 18 dari 28 buah"}
SW = {"gns": "msw_gns", "win": "msw_win"}
for n, b in enumerate(bk, 1):
    bahan = b.kategori == "bahan"
    o += rec(f"kb_{n}", PRE + "kesiapan.butir", kesiapan_id="ks_jar_a_4", kategori=b.kategori, hasil=b.hasil,
             modul_software_id=SW.get(b.nama), modul_bahan_id={"UTP": "mbh_utp4", "KEY": "mbh_key4"}.get(b.nama),
             jumlah_berfungsi=b.berfungsi if b.kategori == "stasiun_kerja" else None, jumlah_dibutuhkan=b.butuh or None,
             lisensi_sah=b.lisensi if b.berbayar else None, jumlah_tersedia=b.tersedia if bahan else None,
             kondisi_baik=True if bahan else None, berlabel=True if bahan else None,
             keterangan=KET.get(b.nama or b.kategori) or None, bahan_pengganti_id="bhn_rj45" if b.pengganti else None,
             alasan_substitusi=b.alasan or None,
             status_substitusi="tidak_ada" if not b.pengganti else "disetujui" if b.disetujui else "menunggu")
for s, j in p.jurnal.items():
    kid = s.kelas.nama
    asis = info[kid][0]
    sah = j.state == "diverifikasi"
    o += rec("j_" + xid[s][2:], PRE + "jurnal", True, sesi_id=xid[s], modul_id="mod_" + s.kelas.mk[3:], jam_mulai_aktual=j.mulai,
             jam_selesai_aktual=j.selesai, topik=j.topik, jumlah_hadir=j.hadir, state=j.state, tanggal=s.tgl, pelapor_id=asis,
             tautan_presensi="https://simpel.example.ac.id/presensi/contoh",
             kendala="Sesi mulai 15 menit terlambat karena PC meja 17 dipindahkan." if xid[s] == "s_web_a_3" else None,
             pengirim_id=asis if j.kirim else None, waktu_kirim=jam(j.kirim, s.selesai + 0.5) if j.kirim else None,
             pemverifikasi_id=s.kelas.dosen[0] if sah else None,
             waktu_verifikasi=jam(j.kirim + timedelta(1), 10) if sah else None, terlambat=j.terlambat)
for n, (e, per) in enumerate([("e_d1", "dosen"), ("e_lab1", "laboran"), ("e_as1", "asisten")], 1):
    o += rec(f"jp_{n}", PRE + "jurnal.petugas", jurnal_id="j_web_a_3", employee_id=e, peran=per, kehadiran="penuh")
for n, (w, u) in enumerate([(8.25, "Sesi dibuka; penjelasan tujuan praktikum dan pembagian kelompok."), (8.75, "Demo manipulasi DOM oleh dosen."),
                            (9.5, "Praktikan mengerjakan latihan 1–3; asisten mendampingi."),
                            (10.25, "Pengumpulan hasil latihan di LeADS; sesi ditutup.")], 1):
    o += rec(f"jl_{n}", PRE + "jurnal.logbook", jurnal_id="j_web_a_3", waktu=w, uraian=u)
o += rec("jr_1", PRE + "jurnal.riwayat", jurnal_id="j_web_a_3", jenis="kirim", waktu="2027-09-20 04:00:00", employee_id="e_as1")
o += rec("jr_2", PRE + "jurnal.riwayat", jurnal_id="j_web_a_3", jenis="kembalikan", waktu="2027-09-20 09:30:00", employee_id="e_d1",
         alasan="Jumlah hadir belum sesuai daftar presensi SIMPEL.")
o += rec("jr_3", PRE + "jurnal.riwayat", jurnal_id="j_web_a_3", jenis="kirim", waktu="2027-09-21 02:15:00", employee_id="e_as1")
(OUT / "data_transaksi.xml").write_text(o + "</odoo>\n")

# ---------------------------------------------------------------- survei dan status monev
o = HEAD
o += rec("srv_genap", "survey.survey", True, title="Survei Kepuasan Praktikum 2026/2027 Genap", jenis_responden="praktikan",
         populasi=v0.populasi, response_rate_lab=round(v0.respons / v0.populasi * 100), tanggal_buka=v0.buka,
         tanggal_tutup=v0.tutup, status_lab=v0.state)
o += rec("srv_ganjil", "survey.survey", True, title="Survei Kepuasan Praktikum 2027/2028 Ganjil", jenis_responden="praktikan",
         populasi=v1.populasi, tanggal_buka=v1.buka, tanggal_tutup=v1.tutup, status_lab=v1.state)
o += rec("ev_genap", PRE + "evaluasi.survei", True, survey_id="srv_genap", tanggal="2027-07-12", pelapor_id="e_kalab",
         keterangan="Rapat evaluasi survei bersama laboran dan koordinator asisten.")
for n, (a, t) in enumerate([("alat", "Rerata 3,1 dari 5. Keluhan utama: PC lambat saat membuka IDE di R-301."),
                            ("bahan", "Rerata 3,9. Bahan praktik jaringan mencukupi."),
                            ("layanan", "Rerata 3,5. Asisten dinilai membantu; jadwal pengganti diumumkan terlambat."),
                            ("keselamatan", "Rerata 4,2. Tidak ada temuan berarti."),
                            ("akses", "Rerata 3,8. Ruang mudah diakses; informasi jadwal perlu lebih awal."),
                            ("pengalaman_belajar", "Rerata 3,4. Modul jelas; contoh kasus perlu diperbarui.")], 1):
    o += rec(f"evk_{n}", PRE + "evaluasi.kesimpulan", evaluasi_id="ev_genap", aspek=a, kesimpulan=t)
assert n == len(ASPEK)
for n, (a, pr, t, pic, tg, rr) in enumerate([("alat", "tinggi", "Tambah RAM PC R-301 menjadi 16 GB", "e_lab1", "2027-08-31", 3.1),
                                             ("layanan", "sedang", "Umumkan sesi pengganti di jadwal terpadu paling lambat H-2", "e_lab2", "2027-09-06", 3.5),
                                             ("pengalaman_belajar", "rendah", "Perbarui contoh kasus di modul versi berikutnya", "e_d1", "2027-08-30", 3.4)], 1):
    o += rec(f"rtl_{n}", PRE + "evaluasi.rtl", evaluasi_id="ev_genap", aspek=a, prioritas=pr, tindakan=t, pic_id=pic, tenggat=tg, rerata_sebelum=rr)


def nm(s):
    return f"{NAMA[s.kelas.mk]} {'AB'['ab'.index(s.kelas.nama[-1])]} P{s.ke}"


def pct(h):
    return f"{h[0] / h[1] * 100:.0f}% ({h[0]}/{h[1]})"


h15, h16, h17, h18 = (p.persen(n, ACUAN) for n in (15, 16, 17, 18))
assert all(g == ["S1"] for _, g in h16[2]) and all(g == ["C1"] for _, g in h18[2])
st = [j.state for j in p.jurnal.values()]
n19, k19, _ = p.pkg19()
k20 = p.pkg20(2)
bh = ", ".join(nm(s) for s in p.pembagi(17, ACUAN))
n_daring = sum(1 for s in p.sesi if s.moda == "daring" and s.state == "terlaksana" and s.tgl <= ACUAN)   # AB-PRK-32: sesi daring tidak dihitung, disebutkan
rows = [("15", "Persiapan 15 (jadwal dan modul)", "Persentase · sesi rencana", pct(h15),
         f"{h15[1]} sesi rencana sampai tanggal acuan: jadwal disahkan dan dipublikasikan, tanpa bentrok, sesuai kapasitas, modul berlaku tersedia.",
         "Penetapan Jadwal, Sesi, Versi Modul"),
        ("16", "Persiapan 16 (kesiapan alat, perangkat lunak, utilitas)", "Persentase · sesi luring terlaksana", pct(h16),
         f"Gagal S1 (diperiksa setelah jam mulai): {', '.join(nm(s) for s, _ in h16[2])}. Sesi daring tidak dihitung: {n_daring}.", "Pemeriksaan Kesiapan"),
        ("17", "Persiapan 17 (bahan, bersyarat)", "Persentase · sesi luring terlaksana yang berbahan", pct(h17),
         f"{bh}: bahan diperiksa sebelum sesi, jumlah dan mutu sesuai. Sesi daring tidak dihitung: {n_daring}.", "Butir Pemeriksaan (bahan)"),
        ("18", "Proses 18 (sesi terlaksana)", "Persentase · sesi rencana", pct(h18),
         f"{h18[0]} sesi berjurnal terverifikasi (1 melalui sesi pengganti). Gagal C1: {st.count('terkirim')} jurnal menunggu verifikasi dan {st.count('draf')} jurnal masih draf.",
         "Sesi, Jurnal Sesi, Perubahan Sesi"),
        ("19", "Evaluasi 19 (penilaian individual)", "Persentase · kelas berbukti (bukti tertaut)", pct((n19, k19)),
         "Tautan penilaian LeADS belum dicatat; diisi setelah UTS.", "Penilaian Kelas, Versi Modul"),
        ("20", "Evaluasi 20 (kepuasan pengguna)", "Kriteria K1–K4 per survei", f"K{k20[1]} (2026/2027 Genap); K{k20[2]} (2027/2028 Ganjil)",
         f"Genap: tingkat respons {v0.respons / v0.populasi * 100:.0f}%, kesimpulan 6 aspek, {len(v0.rtl)} tindak lanjut; K4 menunggu survei Ganjil dievaluasi. Ganjil: ditetapkan, belum dibuka.",
         "Survei, Evaluasi Survei")]
o += "\n    <!-- Hasil get_status() untuk tanggal acuan 24 September 2027, dihitung logika_praktikum.py -->\n"
for n, (pk, ind, jn, stt, rin, sb) in enumerate(rows, 1):
    o += rec("mon_" + pk, PRE + "monev", urutan=n, pkg="PKG-" + pk, indikator=ind, jenis_skor=jn, status=stt, rincian=rin, sumber=sb)
(OUT / "data_survei.xml").write_text(o + "</odoo>\n")
for x in rows:
    print(x[0], x[3], "|", x[4])
print({s: sum(1 for x in p.sesi if x.state == s) for s in ("terjadwal", "terlaksana", "batal")})
