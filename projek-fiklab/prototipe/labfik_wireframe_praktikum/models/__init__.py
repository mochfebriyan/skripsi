"""Model tipis untuk wireframe. Nama model dan field mengikuti design-class-praktikum.md;
aturan bisnis (AB) tidak diterapkan, tombol hanya mengubah status agar tampilan terisi.
Model Core (periode, ruang, mata kuliah, kelas, sesi) dan mixin ditiru seperlunya."""
from odoo import api, fields, models

PENGAJUAN = [("diajukan", "Diajukan"), ("disetujui", "Disetujui"), ("ditolak", "Ditolak"), ("ditarik", "Ditarik")]
JURNAL = [("draf", "Draf"), ("terkirim", "Terkirim"), ("diverifikasi", "Diverifikasi")]
ASPEK = [("alat", "Alat"), ("bahan", "Bahan"), ("layanan", "Layanan"), ("keselamatan", "Keselamatan"),
         ("akses", "Akses"), ("pengalaman_belajar", "Pengalaman belajar")]


def jam(v):
    return "%02d.%02d" % (int(v), round((v % 1) * 60))


# ---------- Core (tiruan) ----------
class Periode(models.Model):
    _name = "labfik.periode"
    _description = "Periode"
    name = fields.Char("Nama", required=True)
    tanggal_mulai = fields.Date("Mulai")
    tanggal_selesai = fields.Date("Selesai")


class Ruang(models.Model):
    _name = "labfik.ruang"
    _description = "Ruang Lab"
    _order = "kode"
    kode = fields.Char("Kode", required=True)
    name = fields.Char("Nama", required=True)
    kapasitas = fields.Integer("Kapasitas")

    @api.depends("kode", "name")
    def _compute_display_name(self):
        for r in self:
            r.display_name = f"{r.kode} {r.name}"


class MataKuliah(models.Model):
    _name = "labfik.mata.kuliah"
    _description = "Mata Kuliah"
    _order = "kode"
    kode = fields.Char("Kode", required=True)
    name = fields.Char("Nama", required=True)
    prodi = fields.Selection([("if", "Informatika"), ("si", "Sistem Informasi")], "Prodi")
    semester = fields.Integer("Semester")
    active = fields.Boolean(default=True)


class Kelas(models.Model):
    _name = "labfik.kelas"
    _description = "Kelas"
    _order = "mata_kuliah_id, name"
    mata_kuliah_id = fields.Many2one("labfik.mata.kuliah", "Mata kuliah", required=True)
    periode_id = fields.Many2one("labfik.periode", "Periode", required=True)
    name = fields.Char("Kelas", required=True)
    jumlah_mahasiswa = fields.Integer("Jumlah mahasiswa")
    dosen_koordinator_id = fields.Many2one("hr.employee", "Dosen koordinator")
    dosen_ids = fields.Many2many("hr.employee", string="Dosen kelas")
    active = fields.Boolean(default=True)

    @api.depends("mata_kuliah_id.name", "name")
    def _compute_display_name(self):
        for r in self:
            r.display_name = f"{r.mata_kuliah_id.name} {r.name}"


class Sesi(models.Model):
    _name = "labfik.sesi"
    _description = "Sesi Praktikum"
    _order = "tanggal, jam_mulai"
    kelas_id = fields.Many2one("labfik.kelas", "Kelas", required=True)
    pertemuan_ke = fields.Integer("Pertemuan ke-")
    jenis_pertemuan = fields.Selection([("praktikum", "Praktikum"), ("uts", "UTS"), ("uas", "UAS")], "Jenis",
                                       default="praktikum")
    moda = fields.Selection([("luring", "Luring"), ("daring", "Daring")], "Moda", default="luring")
    tanggal = fields.Date("Tanggal", required=True)
    jam_mulai = fields.Float("Mulai")
    jam_selesai = fields.Float("Selesai")
    ruang_id = fields.Many2one("labfik.ruang", "Ruang")
    state = fields.Selection([("terjadwal", "Terjadwal"), ("terlaksana", "Terlaksana"), ("batal", "Batal")],
                             "Status", default="terjadwal")
    sesi_asal_id = fields.Many2one("labfik.sesi", "Sesi asal")
    # field hitung di DCD; di wireframe disimpan sebagai nilai rekaan
    is_diganti = fields.Boolean("Diganti")
    is_terpublikasi = fields.Boolean("Terpublikasi", default=True)
    is_ditunda = fields.Boolean("Ditunda")
    is_terlewat = fields.Boolean("Terlewat")
    memenuhi_pkg18 = fields.Boolean("Memenuhi PKG-18")

    @api.depends("kelas_id", "pertemuan_ke")
    def _compute_display_name(self):
        for r in self:
            r.display_name = f"{r.kelas_id.display_name} · P{r.pertemuan_ke}"

    @api.model
    def get_jadwal_terpadu(self, awal, akhir):
        """Sesi luring dan pemakaian disetujui dalam satu daftar (UC-PRK-10)."""
        hari = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
        dom = [("tanggal", ">=", awal), ("tanggal", "<=", akhir)]
        baris = [(s.tanggal, s.jam_mulai, s.jam_selesai, s.ruang_id.display_name,
                  f"{s.kelas_id.display_name}, pertemuan {s.pertemuan_ke}" + (" (sesi pengganti)" if s.sesi_asal_id else ""),
                  "Praktikum", ", ".join(s.kelas_id.dosen_ids.mapped("name")))
                 for s in self.search(dom + [("state", "!=", "batal"), ("moda", "=", "luring"), ("is_terpublikasi", "=", True)])]
        baris += [(p.tanggal, p.jam_mulai, p.jam_selesai, p.ruang_id.display_name, p.keperluan, "Pemakaian lain",
                   p.unit_pemohon) for p in self.env["labfik.praktikum.pemakaian"].search(dom + [("state", "=", "disetujui")])]
        return [(f"{hari[b[0].weekday()]}, {b[0]:%d/%m/%Y}", f"{jam(b[1])}–{jam(b[2])}") + b[3:] for b in sorted(baris)]

    @api.model
    def get_rekaman_konflik(self, awal, akhir):
        """Pemakaian yang ditolak karena bentrok dan sesi yang diganti (KF-PRK-11)."""
        dom = [("tanggal", ">=", awal), ("tanggal", "<=", akhir)]
        hasil = [(f"{p.tanggal:%d/%m/%Y} {jam(p.jam_mulai)}–{jam(p.jam_selesai)}", p.ruang_id.display_name,
                  f"Pemakaian {p.unit_pemohon}", f"Ditolak: {p.alasan_tolak}")
                 for p in self.env["labfik.praktikum.pemakaian"].search(dom + [("karena_bentrok", "=", True)])]
        for s in self.search(dom + [("is_diganti", "=", True)]):
            g = self.search([("sesi_asal_id", "=", s.id)], limit=1)
            hasil.append((f"{s.tanggal:%d/%m/%Y} {jam(s.jam_mulai)}–{jam(s.jam_selesai)}", s.ruang_id.display_name,
                          f"Sesi {s.kelas_id.display_name}, pertemuan {s.pertemuan_ke}",
                          f"Dipindah ke {g.tanggal:%d/%m/%Y} {jam(g.jam_mulai)}–{jam(g.jam_selesai)} ({g.ruang_id.display_name})"))
        return hasil


class EvidenceMixin(models.AbstractModel):
    _name = "labfik.evidence.mixin"
    _description = "Mixin Rekaman Bukti (tiruan)"
    tanggal = fields.Date("Tanggal")
    pelapor_id = fields.Many2one("hr.employee", "Pelapor")
    bukti_ids = fields.Many2many("ir.attachment", string="Bukti")
    keterangan = fields.Text("Keterangan")


# ---------- Pengajuan ----------
class PengajuanMixin(models.AbstractModel):
    _name = "labfik.praktikum.pengajuan.mixin"
    _description = "Mixin Pengajuan (tiruan)"
    state = fields.Selection(PENGAJUAN, "Status", default="diajukan", group_expand="_expand_state")
    pengaju_id = fields.Many2one("hr.employee", "Pengaju")
    tanggal_ajukan = fields.Datetime("Diajukan", readonly=True)
    pemutus_id = fields.Many2one("hr.employee", "Pemutus", readonly=True)
    tanggal_putus = fields.Datetime("Diputuskan", readonly=True)
    alasan_tolak = fields.Text("Alasan ditolak")
    karena_bentrok = fields.Boolean("Ditolak karena bentrok")
    tanggal_tarik = fields.Datetime("Ditarik", readonly=True)

    @api.model
    def _expand_state(self, states, domain, order):
        return [k for k, _ in PENGAJUAN]

    def action_setujui(self):
        self.write({"state": "disetujui", "tanggal_putus": fields.Datetime.now()})

    def action_tolak(self):
        self.write({"state": "ditolak", "tanggal_putus": fields.Datetime.now()})

    def action_tarik(self):
        self.write({"state": "ditarik", "tanggal_tarik": fields.Datetime.now()})


class Pemakaian(models.Model):
    _name = "labfik.praktikum.pemakaian"
    _inherit = ["labfik.praktikum.pengajuan.mixin", "mail.thread"]
    _description = "Pemakaian Lab"
    _order = "tanggal, jam_mulai"
    ruang_id = fields.Many2one("labfik.ruang", "Ruang", required=True)
    tanggal = fields.Date("Tanggal", required=True)
    jam_mulai = fields.Float("Mulai")
    jam_selesai = fields.Float("Selesai")
    keperluan = fields.Text("Keperluan")
    nama_pemohon = fields.Char("Nama pemohon")
    unit_pemohon = fields.Char("Unit pemohon")
    jumlah_peserta = fields.Integer("Jumlah peserta")
    kebutuhan_fasilitas = fields.Text("Kebutuhan fasilitas")
    melebihi_kapasitas = fields.Boolean("Melebihi kapasitas", compute="_compute_melebihi", store=True)

    @api.depends("jumlah_peserta", "ruang_id.kapasitas")
    def _compute_melebihi(self):
        for r in self:
            r.melebihi_kapasitas = bool(r.ruang_id.kapasitas and r.jumlah_peserta > r.ruang_id.kapasitas)

    @api.depends("unit_pemohon", "tanggal")
    def _compute_display_name(self):
        for r in self:
            r.display_name = f"{r.unit_pemohon or 'Pemakaian'} · {r.tanggal or ''}"


class Perubahan(models.Model):
    _name = "labfik.praktikum.perubahan"
    _inherit = ["labfik.praktikum.pengajuan.mixin", "mail.thread"]
    _description = "Perubahan Sesi"
    sesi_id = fields.Many2one("labfik.sesi", "Sesi", required=True)
    jenis = fields.Selection([("pindah", "Pindah jadwal"), ("daring", "Jadi daring"), ("batal", "Batal")], "Jenis")
    alasan = fields.Text("Alasan")
    usulan_tanggal = fields.Date("Usulan tanggal")
    usulan_jam_mulai = fields.Float("Usulan mulai")
    usulan_jam_selesai = fields.Float("Usulan selesai")
    usulan_ruang_id = fields.Many2one("labfik.ruang", "Usulan ruang")

    @api.depends("sesi_id", "jenis")
    def _compute_display_name(self):
        for r in self:
            r.display_name = f"{dict(self._fields['jenis'].selection).get(r.jenis, '')} · {r.sesi_id.display_name}"


# ---------- Modul, kesiapan ----------
class Modul(models.Model):
    _name = "labfik.praktikum.modul"
    _inherit = ["mail.thread"]
    _description = "Versi Modul"
    mata_kuliah_id = fields.Many2one("labfik.mata.kuliah", "Mata kuliah", required=True)
    periode_id = fields.Many2one("labfik.periode", "Periode")
    nomor_versi = fields.Char("Versi", required=True)
    state = fields.Selection([("draf", "Draf"), ("berlaku", "Berlaku"), ("diganti", "Diganti")], "Status",
                             default="draf")
    tanggal_terbit = fields.Date("Terbit")
    penerbit_id = fields.Many2one("hr.employee", "Penerbit")
    tautan_leads = fields.Char("Tautan LeADS")
    catatan_revisi = fields.Text("Catatan revisi")
    software_ids = fields.One2many("labfik.praktikum.modul.software", "modul_id", "Perangkat lunak")
    bahan_ids = fields.One2many("labfik.praktikum.modul.bahan", "modul_id", "Bahan")

    @api.depends("mata_kuliah_id", "nomor_versi")
    def _compute_display_name(self):
        for r in self:
            r.display_name = f"Modul {r.mata_kuliah_id.name} v{r.nomor_versi}"


class Bahan(models.Model):
    _name = "labfik.bahan"
    _description = "Bahan Praktikum (Core, tiruan)"
    kode = fields.Char("Kode", required=True)
    name = fields.Char("Nama", required=True)
    satuan = fields.Char("Satuan")


class ModulSoftware(models.Model):
    _name = "labfik.praktikum.modul.software"
    _description = "Kebutuhan Perangkat Lunak"
    modul_id = fields.Many2one("labfik.praktikum.modul", required=True, ondelete="cascade")
    name = fields.Char("Nama", required=True)
    versi = fields.Char("Versi")
    berbayar = fields.Boolean("Berbayar")

    @api.depends("name", "versi")
    def _compute_display_name(self):
        for r in self:
            r.display_name = f"{r.name} {r.versi or ''}".strip()


class ModulBahan(models.Model):
    _name = "labfik.praktikum.modul.bahan"
    _description = "Kebutuhan Bahan"
    modul_id = fields.Many2one("labfik.praktikum.modul", required=True, ondelete="cascade")
    pertemuan_ke = fields.Integer("Pertemuan ke-", required=True)
    bahan_id = fields.Many2one("labfik.bahan", "Bahan", required=True)
    jumlah_per_mahasiswa = fields.Float("Jumlah per mahasiswa")

    @api.depends("bahan_id")
    def _compute_display_name(self):
        for r in self:
            r.display_name = r.bahan_id.name


class Kesiapan(models.Model):
    _name = "labfik.praktikum.kesiapan"
    _inherit = ["labfik.evidence.mixin", "mail.thread"]
    _description = "Pemeriksaan Kesiapan"
    sesi_id = fields.Many2one("labfik.sesi", "Sesi", required=True)
    waktu_periksa = fields.Datetime("Waktu periksa")
    keputusan = fields.Selection([("siap", "Siap"), ("siap_setelah_perbaikan", "Siap setelah perbaikan"),
                                  ("tunda", "Tunda")], "Keputusan")
    tepat_waktu = fields.Boolean("Tepat waktu")
    jumlah_pc_tersedia = fields.Integer("PC tersedia")
    alat_tidak_tersedia = fields.Char("Alat tidak tersedia")  # DCD: alat_tidak_tersedia_ids (labfik.alat, Core)
    butir_ids = fields.One2many("labfik.praktikum.kesiapan.butir", "kesiapan_id", "Butir pemeriksaan")

    @api.depends("sesi_id")
    def _compute_display_name(self):
        for r in self:
            r.display_name = f"Kesiapan {r.sesi_id.display_name}"


class KesiapanButir(models.Model):
    _name = "labfik.praktikum.kesiapan.butir"
    _description = "Butir Pemeriksaan"
    kesiapan_id = fields.Many2one("labfik.praktikum.kesiapan", required=True, ondelete="cascade")
    kategori = fields.Selection([("stasiun_kerja", "Stasiun kerja"), ("jaringan", "Jaringan"), ("listrik", "Listrik"),
                                 ("proyektor_audio", "Proyektor/audio"), ("software", "Perangkat lunak"),
                                 ("bahan", "Bahan")], "Kategori")
    modul_software_id = fields.Many2one("labfik.praktikum.modul.software", "Perangkat lunak")
    modul_bahan_id = fields.Many2one("labfik.praktikum.modul.bahan", "Bahan")
    berbayar = fields.Boolean(related="modul_software_id.berbayar")  # hanya untuk menyembunyikan kolom lisensi
    hasil = fields.Selection([("baik", "Baik"), ("diperbaiki", "Diperbaiki"), ("bermasalah", "Bermasalah")], "Hasil")
    jumlah_berfungsi = fields.Integer("Berfungsi")
    jumlah_dibutuhkan = fields.Float("Dibutuhkan")
    lisensi_sah = fields.Boolean("Lisensi sah")
    jumlah_tersedia = fields.Float("Tersedia")
    kondisi_baik = fields.Boolean("Kondisi baik")
    berlabel = fields.Boolean("Berlabel")
    tanggal_kedaluwarsa = fields.Date("Kedaluwarsa")
    bahan_pengganti_id = fields.Many2one("labfik.bahan", "Bahan pengganti")
    keterangan = fields.Char("Keterangan")
    alasan_substitusi = fields.Char("Alasan substitusi")
    status_substitusi = fields.Selection([("tidak_ada", "—"), ("menunggu", "Menunggu"), ("disetujui", "Disetujui")],
                                         "Substitusi", default="tidak_ada")

    @api.depends("kategori", "modul_software_id", "modul_bahan_id")
    def _compute_display_name(self):
        for r in self:
            rinci = r.modul_software_id.display_name or r.modul_bahan_id.display_name
            kat = dict(self._fields["kategori"].selection).get(r.kategori, "")
            r.display_name = f"{kat}: {rinci}" if rinci else kat

    def action_setujui_substitusi(self):
        self.write({"status_substitusi": "disetujui", "hasil": "baik"})


# ---------- Jurnal ----------
class Jurnal(models.Model):
    _name = "labfik.praktikum.jurnal"
    _inherit = ["labfik.evidence.mixin", "mail.thread"]
    _description = "Jurnal Sesi"
    _order = "sesi_id"
    sesi_id = fields.Many2one("labfik.sesi", "Sesi", required=True)
    kelas_id = fields.Many2one(related="sesi_id.kelas_id", store=True, string="Kelas")
    modul_id = fields.Many2one("labfik.praktikum.modul", "Modul dipakai")
    jam_mulai_aktual = fields.Float("Mulai aktual")
    jam_selesai_aktual = fields.Float("Selesai aktual")
    topik = fields.Text("Topik")
    jumlah_hadir = fields.Integer("Jumlah hadir")
    tautan_presensi = fields.Char("Tautan presensi")
    kendala = fields.Text("Kendala")
    state = fields.Selection(JURNAL, "Status", default="draf", group_expand="_expand_state")
    waktu_kirim = fields.Datetime("Dikirim", readonly=True)
    pengirim_id = fields.Many2one("hr.employee", "Pengirim", readonly=True)
    pemverifikasi_id = fields.Many2one("hr.employee", "Pemverifikasi", readonly=True)
    waktu_verifikasi = fields.Datetime("Diverifikasi", readonly=True)
    terlambat = fields.Boolean("Terlambat")
    petugas_ids = fields.One2many("labfik.praktikum.jurnal.petugas", "jurnal_id", "Petugas")
    logbook_ids = fields.One2many("labfik.praktikum.jurnal.logbook", "jurnal_id", "Log book")
    riwayat_ids = fields.One2many("labfik.praktikum.jurnal.riwayat", "jurnal_id", "Riwayat")

    @api.model
    def _expand_state(self, states, domain, order):
        return [k for k, _ in JURNAL]

    @api.depends("sesi_id")
    def _compute_display_name(self):
        for r in self:
            r.display_name = f"Jurnal {r.sesi_id.display_name}"

    def action_kirim(self):
        self.write({"state": "terkirim", "waktu_kirim": fields.Datetime.now()})

    def action_verifikasi(self):
        self.write({"state": "diverifikasi", "waktu_verifikasi": fields.Datetime.now()})

    def action_kembalikan(self):
        self.write({"state": "draf"})


class JurnalPetugas(models.Model):
    _name = "labfik.praktikum.jurnal.petugas"
    _description = "Presensi Petugas"
    jurnal_id = fields.Many2one("labfik.praktikum.jurnal", required=True, ondelete="cascade")
    employee_id = fields.Many2one("hr.employee", "Petugas")
    peran = fields.Selection([("dosen", "Dosen"), ("laboran", "Laboran"), ("asisten", "Asisten")], "Peran")
    kehadiran = fields.Selection([("penuh", "Penuh"), ("sebagian", "Sebagian"), ("tidak", "Tidak hadir")], "Kehadiran")
    sesuai_penugasan = fields.Boolean("Sesuai penugasan", default=True)


class JurnalLogbook(models.Model):
    _name = "labfik.praktikum.jurnal.logbook"
    _description = "Entri Log Book"
    _order = "waktu"
    jurnal_id = fields.Many2one("labfik.praktikum.jurnal", required=True, ondelete="cascade")
    waktu = fields.Float("Waktu")
    uraian = fields.Text("Uraian")


class JurnalRiwayat(models.Model):
    _name = "labfik.praktikum.jurnal.riwayat"
    _description = "Riwayat Jurnal"
    _order = "waktu"
    jurnal_id = fields.Many2one("labfik.praktikum.jurnal", required=True, ondelete="cascade")
    jenis = fields.Selection([("kirim", "Kirim"), ("verifikasi", "Verifikasi"), ("kembalikan", "Kembalikan")], "Kejadian")
    waktu = fields.Datetime("Waktu")
    employee_id = fields.Many2one("hr.employee", "Oleh")
    alasan = fields.Text("Alasan")


# ---------- Survei ----------
class Survey(models.Model):
    _inherit = "survey.survey"
    jenis_responden = fields.Selection([("praktikan", "Praktikan"), ("dosen", "Dosen"), ("asisten", "Asisten"),
                                        ("pengguna_ruang", "Pengguna ruang")], "Responden")
    populasi = fields.Integer("Populasi")
    tanggal_buka = fields.Date("Dibuka")
    tanggal_tutup = fields.Date("Ditutup")
    status_lab = fields.Selection([("draf", "Draf"), ("ditetapkan", "Ditetapkan"), ("dievaluasi", "Dievaluasi"),
                                   ("siklus_selesai", "Siklus selesai")], "Status lab", default="draf")
    response_rate_lab = fields.Float("Response rate (%)")  # DCD: response_rate {compute}


class EvaluasiSurvei(models.Model):
    _name = "labfik.praktikum.evaluasi.survei"
    _inherit = ["labfik.evidence.mixin", "mail.thread"]
    _description = "Evaluasi Survei"
    survey_id = fields.Many2one("survey.survey", "Survei", required=True)
    kesimpulan_ids = fields.One2many("labfik.praktikum.evaluasi.kesimpulan", "evaluasi_id", "Kesimpulan")
    rtl_ids = fields.One2many("labfik.praktikum.evaluasi.rtl", "evaluasi_id", "Tindak lanjut")

    @api.depends("survey_id")
    def _compute_display_name(self):
        for r in self:
            r.display_name = f"Evaluasi {r.survey_id.title or ''}"

    bisa_dinilai = fields.Boolean(compute="_compute_bisa_dinilai")  # tampilnya tombol, AB-PRK-30

    def _compute_bisa_dinilai(self):
        for r in self:
            r.bisa_dinilai = bool(self.search([("survey_id.tanggal_buka", ">", r.survey_id.tanggal_tutup)], limit=1))

    def action_nilai_efektivitas(self):
        return True


class EvaluasiKesimpulan(models.Model):
    _name = "labfik.praktikum.evaluasi.kesimpulan"
    _description = "Kesimpulan Aspek"
    evaluasi_id = fields.Many2one("labfik.praktikum.evaluasi.survei", required=True, ondelete="cascade")
    aspek = fields.Selection(ASPEK, "Aspek")
    kesimpulan = fields.Text("Kesimpulan")


class EvaluasiRtl(models.Model):
    _name = "labfik.praktikum.evaluasi.rtl"
    _description = "Rencana Tindak Lanjut"
    evaluasi_id = fields.Many2one("labfik.praktikum.evaluasi.survei", required=True, ondelete="cascade")
    aspek = fields.Selection(ASPEK, "Aspek")
    prioritas = fields.Selection([("tinggi", "Tinggi"), ("sedang", "Sedang"), ("rendah", "Rendah")], "Prioritas")
    tindakan = fields.Text("Tindakan")
    pic_id = fields.Many2one("hr.employee", "PIC")
    tenggat = fields.Date("Tenggat")
    rerata_sebelum = fields.Float("Rerata sebelum")
    rerata_sesudah = fields.Float("Rerata sesudah")
    efektif = fields.Selection([("ya", "Ya"), ("sebagian", "Sebagian"), ("tidak", "Tidak")], "Efektif")
    status = fields.Selection([("terbuka", "Terbuka"), ("dinilai", "Dinilai")], "Status", default="terbuka")


# ---------- Status monev ----------
class Monev(models.Model):
    """Di DCD AbstractModel layanan tanpa tabel; untuk wireframe hasil get_status() disimpan sebagai baris rekaan."""
    _name = "labfik.praktikum.monev"
    _description = "Status Monev Praktikum"
    _order = "urutan"
    urutan = fields.Integer()
    pkg = fields.Char("PKG")
    indikator = fields.Char("Indikator")
    jenis_skor = fields.Char("Jenis skor")
    status = fields.Char("Status")
    rincian = fields.Text("Rincian")
    sumber = fields.Char("Sumber data")
