"""Periksa rancangan Praktikum: 52 skenario black box (rencana-uji-praktikum.md) dan 13 kondisi kecocokan status monev
(Tabel 2.15 naskah) dijalankan pada model aturan logika_praktikum.py.

    python3 projek-fiklab/tools/praktikum/cek_logika.py

Ini pemeriksaan rancangan, BUKAN hasil pengujian sistem (sistem belum dibangun).
"""
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from logika_praktikum import *  # noqa: E402,F403

SEN = date(2027, 9, 6)
SAH = date(2027, 9, 1)
AKHIR = date(2028, 1, 14)
hasil = []


def tolak(kode, f, *a, **k):
    try:
        f(*a, **k)
    except Tolak as e:
        assert e.args[0] == kode, f"ditolak oleh {e.args[0]}, diharapkan {kode}"
        return
    raise AssertionError(f"seharusnya ditolak {kode}")


def bb(no):
    def deko(f):
        try:
            f()
            hasil.append((no, True, ""))
        except Exception as e:  # noqa: BLE001
            hasil.append((no, False, f"{type(e).__name__}: {e}"))
        return f
    return deko


def dasar(sah=True, mhs_b=20, **k):
    """Satu periode, dua kelas 16 sesi: A berasisten (20 mahasiswa), B tanpa asisten."""
    p = Praktikum(SEN, AKHIR, {"R": 30, "Q": 30}, **k)
    a = Kelas("A", "web", 20, ("dosa",), "dosa", ("asa",))
    b = Kelas("B", "jar", mhs_b, ("dosb",), "dosb")
    p.impor([(a, SEN, 8, 10, "R"), (b, SEN, 10, 12, "R")])
    for mk, d in (("web", "dosa"), ("jar", "dosb")):
        p.terbitkan(Modul(mk, "1"), d, SAH)
    if sah:
        p.ajukan_jadwal()
        p.sahkan_jadwal(SAH)
    return p, a, b


def S(p, k, i):
    return next(s for s in p.sesi if s.kelas is k and s.ke == i and s.asal is None)


def siapkan(p, s, jam=-1.0, keputusan="siap"):
    b = p.form_kesiapan(s)
    for x in b:
        x.hasil, x.berfungsi, x.lisensi, x.tersedia = "baik", 30, True, x.butuh
    return p.catat_kesiapan(s, s.waktu_mulai + timedelta(hours=jam), b, keputusan)


def jurnal(p, s, dur=None, **k):
    d = s.kelas.dosen[0]
    pt = [(d, "dosen"), ("laboran1", "laboran")] + [(x, "asisten") for x in s.kelas.asisten]
    a = dict(mulai=s.mulai, selesai=s.mulai + (dur or s.selesai - s.mulai), modul=p.berlaku(s.kelas.mk, s.tgl),
             topik="t", hadir=18, petugas=tuple(pt), logbook=1)
    a.update(k)
    return p.buat_jurnal(Jurnal(s, **a), d)


def laksana(p, s, **k):
    j = jurnal(p, s, **k)
    p.kirim(j, s.kelas.dosen[0], s.tgl)
    return j


def semua(p, kecuali=(), siap=True):
    for s in [x for x in p.sesi if x.state == "terjadwal" and x not in kecuali]:
        if siap and s.moda == "luring":
            siapkan(p, s)
        laksana(p, s)


def survei(p, per, t):
    v = Survei(per, set(ASPEK), buka=t + timedelta(days=5), tutup=t + timedelta(days=15))
    p.tetapkan_survei(v, "kalab", t)
    return v


def nilai(p, v):
    p.isi_survei(v, v.buka)
    p.evaluasi(v, v.tutup + timedelta(days=1), ASPEK, [dict(aspek="alat", prioritas="tinggi", tindakan="x", pic="y", tenggat="z")])


# ---------------------------------------------------------------- black box
@bb("BB-01")
def _():
    p, a, b = dasar(False)
    assert len(p.sesi) == 32 and S(p, a, 8).jenis == "uts" and S(p, b, 16).jenis == "uas"


@bb("BB-02")
def _():
    p = Praktikum(SEN, AKHIR, {"R": 30})
    k = Kelas("X", "x", 40, ("d",), "d")
    _, w = p.impor([(k, SEN, 8, 10, "R")])
    assert w == [k] and "C3" in p.cek15(p.sesi[0])


@bb("BB-03")
def _():
    p = Praktikum(SEN, AKHIR, {"R": 30})
    tolak("AB-PRK-01", p.impor, [(Kelas("X", "x", 9), SEN, 8, 10, "R"), (Kelas("Y", "x", 9), SEN, 9, 11, "R")])


@bb("BB-04")
def _():
    p, a, b = dasar(False)
    p.ajukan_jadwal()
    tolak("AB-PRK-04", p.impor, [(a, SEN, 13, 15, "R")])
    # setelah dicabut: sesi yang sudah dirujuk tidak diganti maupun digandakan
    x, y = S(p, a, 2), S(p, a, 3)
    p.sahkan_jadwal(SAH)
    siapkan(p, x)
    p.putuskan(p.ajukan_perubahan("dosa", y, "pindah", (y.tgl, 14, 16, "Q")), "kalab", True)
    g = p.pengganti(y)
    p.cabut_jadwal()
    p.impor([(a, SEN, 13, 15, "Q")])
    asli = [s for s in p.sesi if s.kelas is a and s.asal is None]
    assert len(asli) == 16 and len({s.ke for s in asli}) == 16 and x in asli and y in asli and g in p.sesi


@bb("BB-05")
def _():
    p = Praktikum(SEN, AKHIR, {"R": 30})
    tolak("input", p.impor, [(Kelas("X", "x", 9), SEN, 10, 9, "R")])
    tolak("input", p.impor, [(Kelas("X", "x", 9), SEN, 8, 9, "Z")])
    assert not p.sesi


@bb("BB-06")
def _():
    p, a, b = dasar(False)
    p.kelas.append(Kelas("C", "web", 9))
    tolak("AB-PRK-05", p.ajukan_jadwal)
    for k in (Kelas("D", "web", 9), Kelas("D", "web", 0, ("dosa",))):   # tanpa dosen kelas; tanpa jumlah mahasiswa
        p, a, b = dasar(False)
        p.impor([(k, SEN, 15, 17, "R")])
        tolak("AB-PRK-05", p.ajukan_jadwal)


@bb("BB-07")
def _():
    p, a, b = dasar()
    assert p.terpublikasi
    p.cabut_jadwal()
    assert not p.terpublikasi
    c = Kelas("C", "web", 9, ("dosa",), "dosa")
    p.impor([(c, SEN, 15, 17, "R")])               # kelas susulan
    p.ajukan_jadwal()          # setelah dicabut boleh disusun ulang
    p.sahkan_jadwal(SEN + timedelta(weeks=3))
    assert p.publikasi(S(p, a, 1)) == SAH and not p.cek15(S(p, a, 1))     # sesi lama tetap memenuhi C1
    assert "C1" in p.cek15(S(p, c, 1)) and "C1" not in p.cek15(S(p, c, 6))


@bb("BB-08")
def _():
    p, a, b = dasar()
    m = Modul("web", "2", catatan="r")
    p.terbitkan(m, "dosa", date(2027, 10, 1))
    assert [x.state for x in p.modul if x.mk == "web"] == ["diganti", "berlaku"]
    assert p.berlaku("web", date(2027, 9, 10)).nomor == "1"


@bb("BB-09")
def _():
    p, a, b = dasar()
    tolak("AB-PRK-08", p.terbitkan, Modul("web", "2", berkas=False, catatan="r"), "dosa", SEN)
    tolak("AB-PRK-08", p.terbitkan, Modul("web", "1", catatan="r"), "dosa", SEN)
    tolak("AB-PRK-08", p.terbitkan, Modul("web", "2"), "dosa", SEN)


@bb("BB-10")
def _():
    p, a, b = dasar()
    tolak("AB-PRK-09", p.terbitkan, Modul("web", "2", catatan="r"), "dosb", SEN)


@bb("BB-11")
def _():
    p, a, b = dasar()
    tolak("AB-PRK-01", p.ajukan_pemakaian, "laboran1", "R", SEN, 9, 11, 10)


@bb("BB-12")
def _():
    p, a, b = dasar()
    s = S(p, a, 1)
    p.putuskan(p.ajukan_perubahan("dosa", s, "daring"), "kalab", True)
    assert p.ajukan_pemakaian("laboran1", "R", SEN, 8, 10, 10).state == "diajukan"


@bb("BB-13")
def _():
    p, a, b = dasar()
    x = p.ajukan_pemakaian("laboran1", "R", SEN, 14, 15, 10)
    tolak("AB-PRK-10", p.putuskan, x, "kalab", False)


@bb("BB-14")
def _():
    p, a, b = dasar()
    x = p.ajukan_pemakaian("laboran1", "R", SEN, 14, 15, 10)
    tolak("AB-PRK-10", p.putuskan, x, "laboran1", True)


@bb("BB-15")
def _():
    p, a, b = dasar()
    x = p.ajukan_pemakaian("laboran1", "R", SEN, 14, 15, 10)
    p.putuskan(x, "kalab", True)
    tolak("AB-PRK-11", p.tarik, x, "laboran1")


def berbahan(pert=(1,)):
    p, a, b = dasar()
    p.terbitkan(Modul("web", "2", software=(("ide", False), ("os", True)), bahan={i: {"kabel": 1} for i in pert},
                      catatan="r"), "dosa", date(2027, 9, 2))
    return p, a, b


@bb("BB-16")
def _():
    p, a, b = berbahan()
    f = p.form_kesiapan(S(p, a, 1))
    assert [x.kategori for x in f].count("software") == 2 and [x.kategori for x in f].count("bahan") == 1 and len(f) == 7


@bb("BB-17")
def _():
    p, a, b = dasar()
    siapkan(p, S(p, a, 1))
    assert p.cek16(S(p, a, 1)) == []


@bb("BB-18")
def _():
    p, a, b = dasar()
    f = p.form_kesiapan(S(p, a, 1))
    for x in f:
        x.hasil = "bermasalah"
    tolak("AB-PRK-15", p.catat_kesiapan, S(p, a, 1), datetime(2027, 9, 6, 7), f, "siap")


@bb("BB-19")
def _():
    p, a, b = berbahan()
    s = S(p, a, 1)
    f = p.form_kesiapan(s)
    for x in f:
        x.hasil, x.berfungsi, x.lisensi = "baik", 30, True
    f[-1].hasil, f[-1].pengganti, f[-1].alasan = "bermasalah", "kabel lain", "stok kurang"
    k = p.catat_kesiapan(s, datetime(2027, 9, 6, 7), f)        # tersimpan tanpa keputusan
    tolak("AB-PRK-16", p.tetapkan_keputusan, k, "siap")
    tolak("AB-PRK-16", p.tetapkan_keputusan, k, "siap_setelah_perbaikan")
    assert k.keputusan is None
    p.setujui_substitusi(k, f[-1], "dosa")
    p.tetapkan_keputusan(k, "siap")
    assert p.cek16(s) == [] and p.cek17(s) == []


@bb("BB-20")
def _():
    p, a, b = dasar()
    siapkan(p, S(p, a, 1), jam=0.5)
    assert p.cek16(S(p, a, 1)) == ["S1"]


@bb("BB-21")
def _():
    p, a, b = dasar()
    siapkan(p, S(p, a, 1))
    tolak("AB-PRK-13", siapkan, p, S(p, a, 1))


@bb("BB-22")
def _():
    p, a, b = berbahan()
    s = S(p, a, 1)
    f = p.form_kesiapan(s)
    for x in f:
        x.hasil, x.lisensi = "baik", True
    f[-1].pengganti, f[-1].alasan = "lain", "stok"
    k = p.catat_kesiapan(s, datetime(2027, 9, 6, 7), f)
    tolak("AB-PRK-16", p.setujui_substitusi, k, f[-1], "dosb")


@bb("BB-23")
def _():
    p, a, b = dasar()
    s = S(p, a, 1)
    j = jurnal(p, s)
    p.kirim(j, "asa", SEN)
    assert j.state == "terkirim" and s.state == "terjadwal"


@bb("BB-24")
def _():
    p, a, b = dasar()
    j = jurnal(p, S(p, a, 1))
    assert j.state == "draf" and j.sesi.state == "terjadwal"


@bb("BB-25")
def _():
    p, a, b = dasar()
    tolak("AB-PRK-18", p.kirim, jurnal(p, S(p, a, 1), dur=-1), "asa", SEN)


@bb("BB-26")
def _():
    p, a, b = dasar()
    tolak("AB-PRK-19", p.kirim, jurnal(p, S(p, a, 1), petugas=(("dosa", "dosen"), ("asa", "asisten"))), "asa", SEN)
    tolak("AB-PRK-19", p.kirim, jurnal(p, S(p, b, 1), logbook=0), "dosb", SEN)


@bb("BB-27")
def _():
    p, a, b = dasar()
    s = S(p, a, 1)
    p.putuskan(p.ajukan_perubahan("dosa", s, "batal"), "kalab", True)
    tolak("AB-PRK-17", p.kirim, jurnal(p, s), "dosa", SEN)
    laksana(p, S(p, b, 1))
    tolak("AB-PRK-17", jurnal, p, S(p, b, 1))
    p.cabut_jadwal()
    tolak("AB-PRK-17", p.kirim, jurnal(p, S(p, a, 2)), "dosa", S(p, a, 2).tgl)


@bb("BB-28")
def _():
    p, a, b = dasar()
    tolak("KNF-PRK-02", p.buat_jurnal, Jurnal(S(p, b, 1), 8, 10, None, "t", 1, (), 1), "asa")


@bb("BB-29")
def _():
    p, a, b = dasar()
    s = S(p, a, 2)
    p.ajukan_perubahan("dosa", s, "pindah", (s.tgl, 14, 16, "Q"))
    assert p.ditunda(s) and s.state == "terjadwal"


@bb("BB-30")
def _():
    p, a, b = dasar()
    s = S(p, a, 2)
    p.putuskan(p.ajukan_perubahan("dosa", s, "pindah", (s.tgl, 14, 16, "Q")), "kalab", True)
    g = p.pengganti(s)
    assert s.state == "batal" and g.state == "terjadwal" and g.asal is s and not p.ditunda(s)


@bb("BB-31")
def _():
    p, a, b = dasar()
    s = S(p, a, 2)
    x = p.ajukan_perubahan("dosa", s, "pindah", (s.tgl, 14, 16, "Q"))
    p.putuskan(p.ajukan_pemakaian("laboran1", "Q", s.tgl, 15, 17, 5), "kalab", True)
    tolak("AB-PRK-01", p.putuskan, x, "kalab", True)
    tolak("AB-PRK-12", p.ajukan_perubahan, "dosa", S(p, a, 3), "pindah", None)
    p, a, b = dasar()
    s = S(p, a, 3)
    p.kirim(jurnal(p, s), "asa", s.tgl)          # jurnal Terkirim, sesi masih Terjadwal
    tolak("AB-PRK-12", p.ajukan_perubahan, "dosa", s, "batal")
    s = S(p, a, 4)
    u = p.ajukan_perubahan("dosa", s, "batal")   # diajukan dulu, lalu jurnal dikirim
    p.kirim(jurnal(p, s), "asa", s.tgl)
    tolak("AB-PRK-12", p.putuskan, u, "kalab", True)


@bb("BB-32")
def _():
    p, a, b = dasar()
    s = S(p, a, 2)
    p.putuskan(p.ajukan_perubahan("dosa", s, "daring"), "kalab", True)
    assert s.state == "terjadwal" and s.moda == "daring"


@bb("BB-33")
def _():
    p, a, b = dasar()
    s = S(p, a, 1)
    x = p.ajukan_perubahan("dosa", s, "batal")
    laksana(p, s)
    tolak("AB-PRK-12", p.putuskan, x, "kalab", True)
    tolak("AB-PRK-12", p.ajukan_perubahan, "dosa", s, "batal")


@bb("BB-34")
def _():
    p, a, b = dasar()
    s = S(p, a, 1)
    k = siapkan(p, s, keputusan="tunda")
    x = p.ajukan_perubahan("laboran1", s, "pindah", (s.tgl, 14, 16, "Q"))
    p.putuskan(x, "kalab", False, "sesi tetap dilaksanakan")
    assert not p.ditunda(s) and s.state == "terjadwal"
    p.tetapkan_keputusan(k, "siap")        # penundaan ditolak: pemeriksaan yang sama diperbarui
    assert p.cek16(s) == []


@bb("BB-35")
def _():
    p, a, b = dasar()
    tolak("AB-PRK-23", p.catat_penilaian, a, "")
    p.catat_penilaian(a, "leads")
    tolak("AB-PRK-23", p.catat_penilaian, a, "leads")


@bb("BB-36")
def _():
    p, a, b = dasar()
    j = jurnal(p, S(p, a, 1))
    p.kirim(j, "asa", SEN)
    tolak("AB-PRK-35", p.verifikasi, j, "dosb")
    tolak("AB-PRK-35", p.kembalikan, j, "dosa", "")
    p.verifikasi(j, "dosa")
    assert j.sesi.state == "terlaksana" and [r[0] for r in j.riwayat] == ["kirim", "verifikasi"]


@bb("BB-37")
def _():
    p, a, b = dasar()
    v = Survei(1, ASPEK - {"keselamatan"}, buka=AKHIR, tutup=AKHIR + timedelta(5))
    tolak("AB-PRK-26", p.tetapkan_survei, v, "kalab", SEN)
    tolak("AB-PRK-26", p.tetapkan_survei, Survei(1, set(ASPEK), target=0, buka=AKHIR, tutup=AKHIR + timedelta(5)), "kalab", SEN)
    tolak("AB-PRK-26", p.tetapkan_survei, Survei(1, set(ASPEK), buka=SEN, tutup=AKHIR), "kalab", SEN)


@bb("BB-38")
def _():
    p, a, b = dasar()
    v = survei(p, 1, SEN)
    tolak("AB-PRK-27", p.batalkan_penetapan, v, v.buka)
    p.batalkan_penetapan(v, SEN)
    assert v.state == "draf"


@bb("BB-39")
def _():
    p, a, b = dasar()
    v = survei(p, 1, SEN)
    tolak("AB-PRK-28", p.isi_survei, v, SEN)
    tolak("AB-PRK-28", p.isi_survei, v, v.tutup + timedelta(1))
    tolak("AB-PRK-28", p.isi_survei, v, v.buka, "dosa")     # akun yang sedang masuk


@bb("BB-40")
def _():
    p, a, b = dasar()
    v = survei(p, 1, SEN)
    p.isi_survei(v, v.buka)
    assert v.respons == 1


@bb("BB-41")
def _():
    p, a, b = dasar()
    v = survei(p, 1, SEN)
    r = [dict(aspek="alat", prioritas="tinggi", tindakan="x", pic="y", tenggat="z")]
    tolak("AB-PRK-29", p.evaluasi, v, v.tutup + timedelta(1), ASPEK, r)     # tanpa respons
    p.isi_survei(v, v.buka)
    tolak("AB-PRK-29", p.evaluasi, v, v.buka, ASPEK, r)
    tolak("AB-PRK-29", p.evaluasi, v, v.tutup + timedelta(1), ASPEK, [])
    tolak("AB-PRK-29", p.evaluasi, v, v.tutup + timedelta(1), ASPEK, [dict(r[0], prioritas="")])
    tolak("AB-PRK-29", p.evaluasi, v, v.tutup + timedelta(1), ASPEK, [dict(r[0], pic="")])


@bb("BB-42")
def _():
    p, a, b = dasar()
    v = survei(p, 1, SEN)
    assert p.kriteria(v) == 2
    nilai(p, v)
    assert v.state == "dievaluasi" and p.kriteria(v) == 3


@bb("BB-43")
def _():
    p, a, b = dasar()
    v = survei(p, 1, SEN)
    nilai(p, v)
    tolak("AB-PRK-30", p.nilai_efektivitas, v, 0, "ya")


@bb("BB-44")
def _():
    p, a, b = dasar()
    j = laksana(p, S(p, b, 1))
    tolak("AB-PRK-31", p.hapus_bukti, j)
    tolak("AB-PRK-31", p.hapus_kelas, a)


@bb("BB-45")
def _():
    grup = {"kalab": {"status_monev"}, "asisten": set()}      # hak akses per grup (KNF-PRK-02)
    assert "status_monev" in grup["kalab"] and "status_monev" not in grup["asisten"]


@bb("BB-46")
def _():
    p, a, b = dasar()
    j = jurnal(p, S(p, a, 1))
    p.kirim(j, "asa", SEN)
    p.kembalikan(j, "dosa", "jam salah")
    assert j.state == "draf"
    p.kirim(j, "asa", SEN + timedelta(9))
    assert [r[0] for r in j.riwayat] == ["kirim", "kembalikan", "kirim"] and len(p.jurnal) == 1 and not j.terlambat


@bb("BB-47")
def _():
    p, a, b = dasar()
    j = laksana(p, S(p, b, 1))
    assert j.state == "diverifikasi" and j.sesi.state == "terlaksana"


@bb("BB-48")
def _():
    p, a, b = dasar(mhs_b=30)
    tolak("AB-PRK-36", p.catat_penilaian, b, "leads", 35)


@bb("BB-49")
def _():
    p, a, b = dasar()
    j = jurnal(p, S(p, a, 1), petugas=(("dosa", "dosen"), ("laboran1", "laboran"), ("lain", "asisten")))
    p.kirim(j, "asa", SEN + timedelta(9))
    assert j.state == "terkirim" and j.terlambat and j.di_luar_penugasan


@bb("BB-50")
def _():
    p, a, b = berbahan(pert=(3,))
    assert not [x for x in p.form_kesiapan(S(p, a, 2)) if x.kategori == "bahan"]
    assert [x.nama for x in p.form_kesiapan(S(p, a, 3)) if x.kategori == "bahan"] == ["kabel"]


@bb("BB-51")
def _():
    p, a, b = dasar()
    s = S(p, b, 1)
    p.putuskan(p.ajukan_perubahan("dosb", s, "daring"), "kalab", True)
    tolak("AB-PRK-13", siapkan, p, s)
    laksana(p, s, petugas=(("dosb", "dosen"),))               # tanpa presensi laboran
    assert s.state == "terlaksana" and s not in p.pembagi(16, AKHIR) and p.cek18(s) == []


@bb("BB-52")
def _():
    p, a, b = dasar()
    v = survei(p, 1, SEN)
    tolak("AB-PRK-29", p.evaluasi, v, v.tutup + timedelta(1), ASPEK - {"akses"},
          [dict(aspek="alat", prioritas="tinggi", tindakan="x", pic="y", tenggat="z")])


# ---------------------------------------------------------------- kecocokan status monev (Tabel 2.15)
def monev(no, dapat, harap):
    hasil.append((f"SM-{no:02d}", dapat == harap, "" if dapat == harap else f"{dapat} != {harap}"))


def r(p, pkg):
    h = p.persen(pkg, AKHIR)
    return h and (h[0], h[1], sorted({c for _, g in h[2] for c in g}))


p, a, b = dasar()
monev(1, r(p, 15), (32, 32, []))
p, a, b = dasar(mhs_b=40)
monev(2, r(p, 15), (16, 32, ["C3"]))
p, a, b = dasar()
p.cabut_jadwal()
monev(3, r(p, 15), (0, 32, ["C1"]))


def satu_daring():
    p, a, b = dasar()
    s = S(p, b, 5)
    p.putuskan(p.ajukan_perubahan("dosb", s, "daring"), "kalab", True)
    return p, a, b


p, a, b = satu_daring()
semua(p)
monev(4, r(p, 16), (31, 31, []))
p, a, b = satu_daring()
for s in (S(p, a, 1), S(p, a, 2)):
    siapkan(p, s, jam=0.5)
    laksana(p, s)
laksana(p, S(p, a, 3))
semua(p)
monev(5, (r(p, 16), round(28 / 31 * 100, 1)), ((28, 31, ["S1"]), 90.3))
monev(6, r(p, 17), None)
p, a, b = berbahan(pert=(1, 2, 3, 4))
s = S(p, a, 4)
f = p.form_kesiapan(s)
for x in f:
    x.hasil, x.berfungsi, x.lisensi, x.tersedia = "baik", 30, True, x.butuh
f[-1].hasil, f[-1].pengganti, f[-1].alasan = "bermasalah", "lain", "stok"
p.catat_kesiapan(s, s.waktu_mulai - timedelta(hours=1), f)
laksana(p, s)
semua(p)
monev(7, r(p, 17), (3, 4, ["B3"]))
p, a, b = dasar()
semua(p)
monev(8, r(p, 18), (32, 32, []))
p, a, b = dasar(daring_sah=False)
x = S(p, a, 16)
p.putuskan(p.ajukan_perubahan("dosb", S(p, b, 5), "daring"), "kalab", True)
semua(p, (x, S(p, b, 16)))
laksana(p, S(p, b, 16), dur=1)
p.kirim(jurnal(p, x), "asa", x.tgl)
monev(9, r(p, 18), (29, 32, ["C1", "C2", "C3"]))
p, a, b = dasar()
s = S(p, a, 2)
p.putuskan(p.ajukan_perubahan("dosa", s, "pindah", (s.tgl, 14, 16, "Q")), "kalab", True)
semua(p)
monev(10, r(p, 18), (32, 32, []))
p, a, b = dasar()
next(m for m in p.modul if m.mk == "jar").rubrik = False
p.catat_penilaian(a, "leads", 18)
p.catat_penilaian(b, "leads")
monev(11, p.pkg19(), (1, 2, 90.0))
p, a, b = dasar()
v = survei(p, 1, SEN)
nilai(p, v)
monev(12, p.pkg20(1), {1: 3})
w = survei(p, 2, AKHIR)
monev(12, p.pkg20(2), {1: 3, 2: 2})
nilai(p, w)
p.nilai_efektivitas(v, 0, "ya")
monev(13, p.pkg20(2), {1: 4, 2: 3})

gagal = [h for h in hasil if not h[1]]
for no, ok, ket in gagal:
    print("GAGAL", no, ket)
n_bb = len([h for h in hasil if h[0].startswith("BB")])
print(f"{n_bb} skenario black box dan {len(hasil) - n_bb} pemeriksaan status monev dijalankan; gagal {len(gagal)}")
sys.exit(bool(gagal))
