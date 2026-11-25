"""Model aturan bisnis modul Pelaksanaan Praktikum yang bisa dijalankan (tanpa Odoo).

Bukan implementasi dan bukan pengujian sistem: hanya alat periksa rancangan, untuk memastikan aturan AB-PRK di
expanded-use-case-praktikum.md tidak saling bertentangan dan perhitungan status monev menghasilkan angka yang benar.
Dipakai cek_logika.py (skenario uji) dan buat_data_wireframe.py (angka laporan wireframe).
"""
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta

ASPEK = {"alat", "bahan", "layanan", "keselamatan", "akses", "pengalaman_belajar"}
TETAP = ["stasiun_kerja", "jaringan", "listrik", "proyektor_audio"]


class Tolak(Exception):
    """Masukan ditolak; argumen pertama = kode aturan."""


def perlu(syarat, kode):
    if not syarat:
        raise Tolak(kode)


@dataclass(eq=False)
class Kelas:
    nama: str
    mk: str
    mhs: int
    dosen: tuple = ()
    koordinator: str = None
    asisten: tuple = ()


@dataclass(eq=False)
class Sesi:
    kelas: Kelas
    ke: int
    tgl: date
    mulai: float
    selesai: float
    ruang: str
    jenis: str = "praktikum"
    moda: str = "luring"
    state: str = "terjadwal"
    asal: object = None
    sejak: int = 0                # jumlah pengesahan saat sesi dibangkitkan

    @property
    def waktu_mulai(self):
        return datetime.combine(self.tgl, datetime.min.time()) + timedelta(hours=self.mulai)


@dataclass(eq=False)
class Modul:
    mk: str
    nomor: str
    terbit: date = None
    state: str = "draf"
    berkas: bool = True
    rubrik: bool = True
    software: tuple = ()          # (nama, berbayar)
    bahan: dict = field(default_factory=dict)   # pertemuan_ke -> {nama: jumlah per mahasiswa}
    catatan: str = ""


@dataclass(eq=False)
class Butir:
    kategori: str
    nama: str = ""
    hasil: str = None
    berfungsi: int = 0
    berbayar: bool = False
    lisensi: bool = False
    butuh: float = 0
    tersedia: float = 0
    layak: bool = True            # kondisi baik, berlabel, belum kedaluwarsa
    pengganti: str = None
    alasan: str = ""
    disetujui: bool = False


@dataclass(eq=False)
class Kesiapan:
    sesi: Sesi
    waktu: datetime
    butir: list
    keputusan: str = None


@dataclass(eq=False)
class Jurnal:
    sesi: Sesi
    mulai: float
    selesai: float
    modul: Modul
    topik: str
    hadir: int
    petugas: tuple                # (nama, peran)
    logbook: int
    state: str = "draf"
    pengirim: str = None
    kirim: date = None
    terlambat: bool = False
    di_luar_penugasan: bool = False
    riwayat: list = field(default_factory=list)


@dataclass(eq=False)
class Pengajuan:
    jenis: str                    # pemakaian | pindah | daring | batal
    pengaju: str
    ruang: str = None
    tgl: date = None
    mulai: float = 0
    selesai: float = 0
    peserta: int = 0
    sesi: Sesi = None
    state: str = "diajukan"
    alasan_tolak: str = ""
    karena_bentrok: bool = False
    pengganti: Sesi = None
    melebihi: bool = False


@dataclass(eq=False)
class Survei:
    periode: int                  # urutan periode
    aspek: set
    terbuka: bool = True
    populasi: int = 100
    target: float = 50
    buka: date = None
    tutup: date = None
    tetap: date = None
    respons: int = 0
    kesimpulan: set = field(default_factory=set)
    rtl: list = field(default_factory=list)     # dict aspek, tindakan, pic, tenggat, efektif

    @property
    def state(self):
        if not self.tetap:
            return "draf"
        if not self.kesimpulan:
            return "ditetapkan"
        return "siklus_selesai" if self.rtl and all(r.get("efektif") for r in self.rtl) else "dievaluasi"


class Praktikum:
    def __init__(self, mulai, selesai, ruang, kalab="kalab", ambang=0.8, batas_hari=2, daring_sah=True):
        self.mulai, self.selesai, self.ruang, self.kalab = mulai, selesai, ruang, kalab
        self.ambang, self.batas_hari, self.daring_sah = ambang, batas_hari, daring_sah
        self.kelas, self.sesi, self.modul, self.pengajuan = [], [], [], []
        self.kesiapan, self.jurnal, self.penilaian, self.survei = {}, {}, {}, []
        self.jadwal, self.sah = None, []       # sah: riwayat tanggal pengesahan

    # ---------- jadwal (AB-01..06)
    def bentrok(self, ruang, tgl, mulai, selesai, kecuali=()):
        """Sesi luring yang tidak Batal dan pemakaian Disetujui yang beririsan (AB-PRK-01)."""
        hasil = [s for s in self.sesi if s not in kecuali and s.moda == "luring" and s.state != "batal"]
        hasil += [p for p in self.pengajuan if p.jenis == "pemakaian" and p.state == "disetujui" and p not in kecuali]
        return [h for h in hasil if h.ruang == ruang and h.tgl == tgl and h.mulai < selesai and mulai < h.selesai]

    def dirujuk(self, s):
        """Sesi yang sudah dirujuk jurnal, kesiapan, atau perubahan (termasuk sebagai pengganti): tidak diganti (AB-PRK-04)."""
        return s in self.jurnal or s in self.kesiapan or s.asal is not None or any(
            getattr(p, "sesi", None) is s for p in self.pengajuan)

    def impor(self, baris):
        """baris: (kelas, tanggal pertama, mulai, selesai, ruang). Kembali (sesi baru, peringatan kapasitas)."""
        perlu(self.jadwal not in ("diajukan", "disahkan"), "AB-PRK-04")
        baru, warn = [], []
        for k, t, m, s, r in baris:
            perlu(m < s and r in self.ruang, "input")
        for k, t, m, s, r in baris:
            lama = [x for x in self.sesi if x.kelas is k]
            for x in lama:
                if not self.dirujuk(x):
                    self.sesi.remove(x)
            tetap = {x.ke for x in lama if self.dirujuk(x)}
            calon = [Sesi(k, i + 1, t + timedelta(weeks=i), m, s, r, {7: "uts", 15: "uas"}.get(i, "praktikum"))
                     for i in range(16) if i + 1 not in tetap]
            perlu(not any(self.bentrok(r, c.tgl, m, s) for c in calon), "AB-PRK-01")
            if k.mhs > self.ruang[r]:
                warn.append(k)
            if k not in self.kelas:
                self.kelas.append(k)
            for c in calon:
                c.sejak = len(self.sah)
            self.sesi += calon
            baru += calon
        return baru, warn

    def ajukan_jadwal(self):
        perlu(self.jadwal not in ("diajukan", "disahkan"), "AB-PRK-05")
        perlu(all(k.mhs and k.dosen and any(s.kelas is k for s in self.sesi) for k in self.kelas), "AB-PRK-05")
        self.jadwal = "diajukan"

    def sahkan_jadwal(self, tgl):
        perlu(self.jadwal == "diajukan", "AB-PRK-05")
        self.jadwal = "disahkan"
        self.sah.append(tgl)

    def publikasi(self, s):
        """Tanggal pengesahan pertama sejak sesi itu dibangkitkan; tetap walau jadwal dicabut lalu disahkan ulang (AB-PRK-06)."""
        return self.sah[s.sejak] if self.terpublikasi and len(self.sah) > s.sejak else None

    def cabut_jadwal(self):
        self.jadwal = "dicabut"

    @property
    def terpublikasi(self):
        return self.jadwal == "disahkan"          # AB-PRK-06

    def ditunda(self, s):
        return any(p.sesi is s and p.state == "diajukan" for p in self.pengajuan)

    def pengganti(self, s):
        return next((x for x in self.sesi if x.asal is s), None)

    # ---------- modul (AB-07..09)
    def terbitkan(self, m, dosen, tgl):
        kelas = [k for k in self.kelas if k.mk == m.mk]
        koor = {k.koordinator for k in kelas if k.koordinator}
        perlu(dosen in (koor or {d for k in kelas for d in k.dosen}), "AB-PRK-09")
        lama = [x for x in self.modul if x.mk == m.mk and x.state != "draf"]
        perlu(m.berkas and m.nomor not in {x.nomor for x in lama} and (not lama or m.catatan), "AB-PRK-08")
        for x in lama:
            x.state = "diganti"
        m.state, m.terbit = "berlaku", tgl
        self.modul.append(m)

    def berlaku(self, mk, tgl):
        calon = [m for m in self.modul if m.mk == mk and m.terbit and m.terbit < tgl]
        return max(calon, key=lambda m: m.terbit, default=None)

    # ---------- pengajuan (AB-10..12)
    def ajukan_pemakaian(self, pengaju, ruang, tgl, mulai, selesai, peserta):
        perlu(not self.bentrok(ruang, tgl, mulai, selesai), "AB-PRK-01")
        p = Pengajuan("pemakaian", pengaju, ruang, tgl, mulai, selesai, peserta, melebihi=peserta > self.ruang[ruang])
        self.pengajuan.append(p)
        return p

    def ajukan_perubahan(self, pengaju, sesi, jenis, usulan=None):
        perlu(sesi.state == "terjadwal" and sesi not in self.jurnal, "AB-PRK-12")
        if jenis == "pindah":
            perlu(usulan, "AB-PRK-12")
            perlu(not self.bentrok(usulan[3], usulan[0], usulan[1], usulan[2], (sesi,)), "AB-PRK-12")
        p = Pengajuan(jenis, pengaju, sesi=sesi)
        if usulan:
            p.tgl, p.mulai, p.selesai, p.ruang = usulan
        self.pengajuan.append(p)
        return p

    def putuskan(self, p, oleh, setuju, alasan="", karena_bentrok=False):
        """Template Method action_putuskan(): status, wewenang, alasan, hook sebelum, catat, hook efek."""
        perlu(p.state == "diajukan", "AB-PRK-11")
        perlu(oleh == self.kalab, "AB-PRK-10")
        if not setuju:
            perlu(alasan, "AB-PRK-10")
            p.state, p.alasan_tolak, p.karena_bentrok = "ditolak", alasan, karena_bentrok
            return
        if p.jenis == "pemakaian":
            perlu(not self.bentrok(p.ruang, p.tgl, p.mulai, p.selesai), "AB-PRK-01")
        else:
            perlu(p.sesi.state == "terjadwal" and p.sesi not in self.jurnal, "AB-PRK-12")
            if p.jenis == "pindah":
                perlu(not self.bentrok(p.ruang, p.tgl, p.mulai, p.selesai, (p.sesi,)), "AB-PRK-01")
        p.state = "disetujui"
        if p.jenis == "pindah":
            p.pengganti = Sesi(p.sesi.kelas, p.sesi.ke, p.tgl, p.mulai, p.selesai, p.ruang, p.sesi.jenis, asal=p.sesi)
            self.sesi.append(p.pengganti)
            p.sesi.state = "batal"
        elif p.jenis == "daring":
            p.sesi.moda = "daring"
        elif p.jenis == "batal":
            p.sesi.state = "batal"

    def tarik(self, p, oleh):
        perlu(p.state == "diajukan" and oleh == p.pengaju, "AB-PRK-11")
        p.state = "ditarik"

    # ---------- kesiapan (AB-13..16)
    def form_kesiapan(self, s):
        """Butir dari kategori tetap + software modul + bahan modul untuk pertemuan sesi itu (AB-PRK-14)."""
        m = self.berlaku(s.kelas.mk, s.tgl)
        b = [Butir(k, butuh=s.kelas.mhs if k == "stasiun_kerja" else 0) for k in TETAP]
        if m:
            b += [Butir("software", n, berbayar=bayar) for n, bayar in m.software]
            b += [Butir("bahan", n, butuh=j * s.kelas.mhs) for n, j in m.bahan.get(s.ke, {}).items()]
        return b

    def catat_kesiapan(self, s, waktu, butir, keputusan=None):
        perlu(s.moda == "luring" and s.state == "terjadwal" and self.terpublikasi and s not in self.kesiapan, "AB-PRK-13")
        for b in butir:
            if b.kategori == "software" and b.berbayar:
                perlu(b.lisensi or b.hasil == "bermasalah", "AB-PRK-14")
        k = Kesiapan(s, waktu, butir)
        self.tetapkan_keputusan(k, keputusan)
        self.kesiapan[s] = k
        return k

    def tetapkan_keputusan(self, k, keputusan):
        if keputusan in ("siap", "siap_setelah_perbaikan"):
            perlu(not any(b.pengganti and not b.disetujui for b in k.butir), "AB-PRK-16")
            perlu(all(b.hasil in ("baik", "diperbaiki") for b in k.butir), "AB-PRK-15")
        k.keputusan = keputusan

    def setujui_substitusi(self, k, b, dosen):
        perlu(dosen in k.sesi.kelas.dosen and b.pengganti and b.alasan, "AB-PRK-16")
        b.disetujui, b.hasil = True, "baik"

    # ---------- jurnal (AB-17..22, 35)
    def buat_jurnal(self, j, oleh):
        perlu(oleh in j.sesi.kelas.dosen + j.sesi.kelas.asisten or oleh.startswith("laboran"), "KNF-PRK-02")
        perlu(j.sesi not in self.jurnal, "AB-PRK-17")
        self.jurnal[j.sesi] = j
        return j

    def kirim(self, j, oleh, tgl):
        s = j.sesi
        perlu(j.state == "draf" and s.state == "terjadwal" and self.terpublikasi and s.tgl <= tgl, "AB-PRK-17")
        perlu(j.selesai > j.mulai, "AB-PRK-18")
        peran = {p for _, p in j.petugas}
        wajib = {"dosen"} | ({"laboran"} if s.moda == "luring" else set()) | ({"asisten"} if s.kelas.asisten else set())
        perlu(wajib <= peran and j.hadir > 0 and j.modul and j.topik and j.logbook > 0, "AB-PRK-19")
        if j.kirim is None:
            j.kirim, j.terlambat = tgl, (tgl - s.tgl).days > self.batas_hari
        j.di_luar_penugasan = any(p == "asisten" and n not in s.kelas.asisten for n, p in j.petugas)
        j.state, j.pengirim = "terkirim", oleh
        j.riwayat.append(("kirim", oleh, ""))
        if oleh in s.kelas.dosen:
            self.verifikasi(j, oleh)

    def verifikasi(self, j, oleh):
        perlu(j.state == "terkirim" and oleh in j.sesi.kelas.dosen, "AB-PRK-35")
        j.state = "diverifikasi"
        j.riwayat.append(("verifikasi", oleh, ""))
        j.sesi.state = "terlaksana"

    def kembalikan(self, j, oleh, alasan):
        perlu(j.state == "terkirim" and oleh in j.sesi.kelas.dosen and alasan, "AB-PRK-35")
        j.state = "draf"
        j.riwayat.append(("kembalikan", oleh, alasan))

    def hapus_bukti(self, _):
        raise Tolak("AB-PRK-31")

    def hapus_kelas(self, k):
        perlu(not any(s.kelas is k for s in self.sesi), "AB-PRK-31")

    # ---------- penilaian (AB-23, 36)
    def catat_penilaian(self, k, tautan, lengkap=None):
        perlu(tautan and k not in self.penilaian, "AB-PRK-23")
        perlu(lengkap is None or 0 <= lengkap <= k.mhs, "AB-PRK-36")
        self.penilaian[k] = lengkap

    # ---------- survei (AB-26..30)
    def tetapkan_survei(self, v, oleh, tgl):
        perlu(oleh == self.kalab and v.aspek == ASPEK and v.terbuka and v.populasi > 0 and v.target > 0
              and v.buka > tgl and v.tutup > v.buka, "AB-PRK-26")
        v.tetap = tgl
        if v not in self.survei:
            self.survei.append(v)

    def batalkan_penetapan(self, v, tgl):
        perlu(v.tetap and tgl < v.buka, "AB-PRK-27")
        v.tetap = None

    def isi_survei(self, v, tgl, akun=None):
        perlu(akun is None and v.tetap and v.buka <= tgl <= v.tutup, "AB-PRK-28")
        v.respons += 1

    def evaluasi(self, v, tgl, kesimpulan, rtl):
        perlu(v.tetap and tgl > v.tutup and v.respons > 0 and not v.kesimpulan and set(kesimpulan) == ASPEK and rtl
              and all(r.get(x) for r in rtl for x in ("aspek", "prioritas", "tindakan", "pic", "tenggat")), "AB-PRK-29")
        v.kesimpulan, v.rtl = set(kesimpulan), rtl

    def nilai_efektivitas(self, v, i, nilai):
        nxt = next((x for x in self.survei if x.periode == v.periode + 1), None)
        perlu(v.state == "dievaluasi" and nxt and nxt.kesimpulan, "AB-PRK-30")
        v.rtl[i]["efektif"] = nilai

    # ---------- status monev (AB-22, 32..34)
    def cek15(self, s):
        m = self.berlaku(s.kelas.mk, s.tgl)
        g = []
        t = self.publikasi(s)
        if not (t and t < s.tgl):
            g.append("C1")
        if s.moda == "luring" and s.state != "batal":     # sesi daring dan Batal tidak memakai ruang
            lain = [x for x in self.sesi if x is not s and x.moda == "luring" and x.state != "batal"]
            lain += [p for p in self.pengajuan if p.jenis == "pemakaian" and p.state == "disetujui"]
            if any(x.ruang == s.ruang and x.tgl == s.tgl and x.mulai < s.selesai and s.mulai < x.selesai for x in lain):
                g.append("C2")
        if s.kelas.mhs > self.ruang[s.ruang]:
            g.append("C3")
        if not m:
            g.append("C4")
        return g

    def cek16(self, s):
        k = self.kesiapan.get(s)
        if not k:
            return ["S1"]
        g, umum = [], [b for b in k.butir if b.kategori != "bahan"]
        if k.waktu >= s.waktu_mulai:
            g.append("S1")
        sk = next(b for b in k.butir if b.kategori == "stasiun_kerja")
        if any(b.hasil not in ("baik", "diperbaiki") for b in umum) or sk.berfungsi < s.kelas.mhs:
            g.append("S2")
        m = self.berlaku(s.kelas.mk, s.tgl)
        ada = {b.nama: b for b in k.butir if b.kategori == "software"}
        if m and any(n not in ada or ada[n].hasil != "baik" or (bayar and not ada[n].lisensi) for n, bayar in m.software):
            g.append("S3")
        if k.keputusan not in ("siap", "siap_setelah_perbaikan"):
            g.append("S4")
        return g

    def cek17(self, s):
        k, m = self.kesiapan.get(s), self.berlaku(s.kelas.mk, s.tgl)
        butuh = m.bahan.get(s.ke, {})
        butir = {b.nama: b for b in (k.butir if k else []) if b.kategori == "bahan"}
        g = []
        if not k or k.waktu >= s.waktu_mulai or any(n not in butir for n in butuh):
            g.append("B1")
        if any(not b.pengganti and (b.tersedia < b.butuh or not b.layak or b.hasil == "bermasalah") for b in butir.values()):
            g.append("B2")
        if any(b.pengganti and not b.disetujui for b in butir.values()):
            g.append("B3")
        return g

    def cek18(self, s):
        p = self.pengganti(s)
        if s.state == "batal":
            return self.cek18(p) if p and p.tgl <= self.selesai else ["C1"]
        j = self.jurnal.get(s)
        if not j or j.state != "diverifikasi":
            return ["C1"]
        g = []
        if s.moda == "daring" and not self.daring_sah:
            g.append("C2")
        if j.selesai - j.mulai < self.ambang * (s.selesai - s.mulai):
            g.append("C3")
        if j.modul is not self.berlaku(s.kelas.mk, s.tgl) or not j.topik:
            g.append("C4")
        if not j.petugas or not j.hadir or not j.logbook:
            g.append("C5")
        return g

    def pembagi(self, pkg, acuan):
        """AB-PRK-32: sampai tanggal acuan. 15, 18 sesi rencana; 16 sesi luring Terlaksana; 17 bagian 16 yang berbahan."""
        s = [x for x in self.sesi if x.tgl <= acuan]
        if pkg in (15, 18):
            return [x for x in s if x.asal is None]
        s = [x for x in s if x.state == "terlaksana" and x.moda == "luring"]
        if pkg == 17:
            s = [x for x in s if (self.berlaku(x.kelas.mk, x.tgl) or Modul("", "")).bahan.get(x.ke)]
        return s

    def persen(self, pkg, acuan):
        """Kembali (memenuhi, pembagi, [(sesi, cek gagal)]); None bila tidak berlaku."""
        unit = self.pembagi(pkg, acuan)
        if pkg == 17 and not unit:
            return None
        gagal = [(s, g) for s in unit if (g := getattr(self, f"cek{pkg}")(s))]
        return len(unit) - len(gagal), len(unit), gagal

    def pkg19(self):
        """Kelas berbukti (tautan + rubrik), semua kelas, persentase indikatif praktikan lengkap pada kelas berrekap."""
        rubrik = {m.mk for m in self.modul if m.state == "berlaku" and m.rubrik}
        berbukti = [k for k in self.kelas if k in self.penilaian and k.mk in rubrik]
        rekap = [k for k in self.penilaian if self.penilaian[k] is not None]
        ind = sum(self.penilaian[k] for k in rekap) / sum(k.mhs for k in rekap) * 100 if rekap else None
        return len(berbukti), len(self.kelas), ind

    def kriteria(self, v):
        """AB-PRK-34 untuk satu survei: kriteria tertinggi yang lengkap berurutan."""
        cek = [bool(v.tetap and v.tetap < v.buka), v.aspek == ASPEK and v.terbuka and v.target > 0,
               v.respons > 0 and v.kesimpulan == ASPEK and bool(v.rtl), v.state == "siklus_selesai"]
        return next((i for i, ok in enumerate(cek) if not ok), 4)

    def pkg20(self, periode):
        """Survei periode itu dan periode sebelumnya, karena K4 baru lengkap pada periode berikutnya."""
        return {v.periode: self.kriteria(v) for v in self.survei if v.periode in (periode, periode - 1)}
