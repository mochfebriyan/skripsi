"""Tambal class-praktikum.drawio: sisipkan kelas view inti (V1-V6) ke halaman DCD yang sudah ada.

Langkah 4 wireframe-CLAUDE.md. File drawio diedit langsung (bukan dibuat ulang dari design_class.py)
agar rapian manual tidak tertimpa. Aman dijalankan ulang: sel berprefiks <halaman>-v- dihapus dulu.

    python3 -I projek-fiklab/tools/drawio/praktikum/tambah_kelas_view.py projek-fiklab/rancangan/class-praktikum.drawio

Catatan: bila design_class.py dijalankan ulang, kelas view hilang; jalankan skrip ini lagi sesudahnya.
"""
import sys
import xml.etree.ElementTree as ET

FONT = "fontFamily=Times New Roman;"
BOX = ("swimlane;fontStyle=0;align=center;verticalAlign=top;childLayout=stackLayout;horizontal=1;startSize=55;"
       "horizontalStack=0;resizeParent=1;resizeParentMax=0;resizeLast=0;collapsible=0;marginBottom=0;whiteSpace=wrap;"
       "html=1;fontSize=12;fillColor=#FFFFFF;strokeColor=#000000;swimlaneFillColor=#FFFFFF;" + FONT)
TXT = ("text;strokeColor=none;fillColor=none;align=left;verticalAlign=top;spacingLeft=4;spacingRight=4;overflow=hidden;"
       "rotatable=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;whiteSpace=wrap;html=1;fontSize=11;" + FONT)
SEP = ("line;strokeWidth=1;fillColor=none;align=left;verticalAlign=middle;spacingTop=-1;spacingLeft=3;spacingRight=3;"
       "rotatable=0;labelPosition=right;points=[];portConstraint=eastwest;strokeColor=inherit;html=1;")
EDGE = ("endArrow=open;endFill=0;endSize=10;html=1;edgeStyle=orthogonalEdgeStyle;rounded=0;strokeColor=#000000;"
        "dashed=1;fontSize=10;" + FONT + "labelBackgroundColor=#FFFFFF;")
I = "&nbsp;&nbsp;&nbsp;&nbsp;"

# halaman, kode, x, y, lebar, stereotype, xml id, keterangan, atribut, operasi, target, exit, entry, x belok
VIEWS = [
    ("prk-dcd1", "cal", 420, 700, 380, "calendar", "sesi_view_calendar",
     "Kalender Jadwal Terpadu → labfik.sesi (UC-PRK-10)",
     ["date_start: tanggal · mode: month · quick_create: False",
      "color: ruang_id · panel filter: ruang_id, kelas_id",
      "tampil: kelas_id, pertemuan_ke, jam_mulai, jam_selesai,",
      I + "ruang_id, moda, state",
      "filter: Terpublikasi (is_terpublikasi), Ditunda (is_ditunda)"],
     ["+ klik sesi → form Sesi (status_sesi)"],
     "prk-dcd1-sesx", (0.5, 0), (0.2, 1), None),
    ("prk-dcd1", "piv", 880, 700, 320, "pivot", "sesi_view_pivot",
     "Pivot Pelaksanaan → labfik.sesi (UC-PRK-16)",
     ["row: kelas_id · col: state",
      "measure: jumlah sesi (__count)",
      "filter: Periode, Terlewat (is_terlewat),",
      I + "Memenuhi PKG-18 (memenuhi_pkg18)"],
     ["+ klik sel → daftar sesi (drill-down)"],
     "prk-dcd1-sesx", (0.5, 0), (0.526, 1), None),
    ("prk-dcd2", "kan", 40, 640, 420, "kanban", "pemakaian_view_kanban",
     "Kanban Pemakaian Lab → labfik.praktikum.pemakaian (UC-PRK-07, 08, 09)",
     ["default_group_by: state (diajukan · disetujui · ditolak · ditarik)",
      "kartu: nama_pemohon, unit_pemohon, ruang_id, tanggal,",
      I + "jam_mulai–jam_selesai, jumlah_peserta",
      "penanda: melebihi_kapasitas, karena_bentrok",
      "records_draggable: False (status hanya lewat tombol, AB-PRK-10)",
      "filter: Menunggu keputusan (state = diajukan)"],
     ["+ klik kartu → form: [Setujui | Tolak] → action_putuskan(hasil,",
      I + "alasan, karena_bentrok) {groups: labfik_kalab} (UC-PRK-08)",
      "+ [Tarik] → action_tarik() (O, UC-PRK-09)"],
     "prk-dcd2-pml", (1, 0.1), (0.105, 1), [(480, "s"), (480, 344), (560, 344)]),
    ("prk-dcd3", "frm", 40, 400, 370, "form", "kesiapan_view_form",
     "Form Pemeriksaan Kesiapan → labfik.praktikum.kesiapan (UC-PRK-11, 12)",
     ["isi: sesi_id, waktu_periksa, pelapor_id (pemeriksa),",
      I + "tepat_waktu, keputusan (radio)",
      "peringatan (O): alat_tidak_tersedia_ids, jumlah_pc_tersedia",
      "tab Butir: butir_ids (kategori, hasil, jumlah_berfungsi,",
      I + "lisensi_sah, jumlah_tersedia, tanggal_kedaluwarsa,",
      I + "alasan_substitusi, status_substitusi)",
      "tab Bukti: bukti_ids, keterangan"],
     ["+ [Simpan] → catat(sesi, hasil_butir, keputusan)",
      I + "(AB-PRK-13, 15)",
      "+ butir [Setujui] → action_setujui_substitusi()",
      I + "{groups: labfik_dosen} (UC-PRK-12, AB-PRK-16)"],
     "prk-dcd3-ksp", (1, 0.15), (0, 0.85), 420),
    ("prk-dcd4", "frm", 40, 700, 370, "form", "jurnal_view_form",
     "Form Jurnal Sesi → labfik.praktikum.jurnal (UC-PRK-13, 29)",
     ["header: state (statusbar draf · terkirim · diverifikasi), terlambat",
      "isi: sesi_id, modul_id, jam_mulai_aktual, jam_selesai_aktual,",
      I + "topik, jumlah_hadir, tautan_presensi, kendala",
      "pengiriman: pengirim_id, waktu_kirim, pemverifikasi_id,",
      I + "waktu_verifikasi (readonly)",
      "tab Petugas: petugas_ids · tab Log Book: logbook_ids",
      "tab Foto: bukti_ids · tab Riwayat: riwayat_ids (readonly)",
      "filter: Perlu verifikasi (state = terkirim, kelas saya)"],
     ["+ [Kirim] → action_kirim() (AB-PRK-17, 19)",
      "+ [Verifikasi] → action_verifikasi() {dosen kelas, AB-PRK-35}",
      "+ [Kembalikan] → action_kembalikan(alasan) {dosen kelas}"],
     "prk-dcd4-jur", (1, 0.1), (0, 0.95), 420),
    ("prk-dcd5", "frm", 1820, 60, 400, "form", "evaluasi_survei_view_form",
     "Form Evaluasi Survei → labfik.praktikum.evaluasi.survei (UC-PRK-23, 24)",
     ["isi: survey_id, tanggal, pelapor_id",
      "tab Kesimpulan: kesimpulan_ids (aspek, kesimpulan)",
      "tab Tindak Lanjut: rtl_ids (aspek, prioritas, tindakan,",
      I + "pic_id, tenggat, rerata_sebelum, rerata_sesudah,",
      I + "efektif, status)",
      "tab Bukti: bukti_ids, keterangan"],
     ["+ [Simpan] → create() (AB-PRK-29)",
      "+ [Nilai Efektivitas] → action_nilai_efektivitas(nilai)",
      I + "{groups: labfik_kalab} (UC-PRK-24, AB-PRK-30)"],
     "prk-dcd5-evs", (0, 0.2), (1, 0.5), None),
]

NOTE = ("<b>Kelas view</b> (wireframe-CLAUDE.md langkah 4; Wazlawick 2024 §16.3, §16.6)<br>"
        "• Stereotype = jenis view Odoo: «calendar», «pivot», «kanban», «form». Nama tebal = XML ID <code>ir.ui.view</code>; "
        "baris kecil = judul layar → model utama (UC).<br>"
        "• Atribut = field yang tampil per bagian layar + atribut arsitektur view (<code>date_start</code>, "
        "<code>default_group_by</code>, <code>row/col/measure</code>). Operasi = tombol → method (bagian 5 dokumen DCD).<br>"
        "• Garis putus-putus berpanah terbuka «view» = dependensi dari view ke model utamanya; model tidak bergantung "
        "pada view. Model lain terlacak lewat field relasi.<br>"
        "• Hanya 6 view inti yang digambar (design-class-praktikum.md bagian 11.4); view lain ada di matriks bagian 11.2. "
        "Gantt tidak dipakai (hanya ada di Odoo Enterprise); jadwal memakai calendar.")


def cell(root, geo=None, **a):
    c = ET.SubElement(root, "mxCell", {k: str(v) for k, v in a.items()})
    g = None
    if geo is not None:
        g = ET.SubElement(c, "mxGeometry", {k: str(v) for k, v in geo.items()})
        g.set("as", "geometry")
    return c, g


def main(path):
    tree = ET.parse(path)
    diagrams = {d.get("id"): d for d in tree.getroot().iter("diagram")}
    for d in diagrams.values():
        root = d.find("mxGraphModel/root")
        for c in list(root):
            cid = c.get("id") or ""
            if cid.startswith(d.get("id") + "-v-") or cid == "prk-dcd-notes-view":
                root.remove(c)
    for page, kode, x, y, w, stereo, xid, ket, attrs, ops, target, ex, en, bx in VIEWS:
        model = diagrams[page].find("mxGraphModel")
        root = model.find("root")
        vid = f"{page}-v-{kode}"
        ha, hm = 15 * len(attrs) + 8, 15 * len(ops) + 8
        h = 55 + ha + 8 + hm
        cell(root, id=vid, value=f"«{stereo}»<br><b>{xid}</b><br><font style='font-size:10px'>{ket}</font>",
             style=BOX, vertex=1, parent=1, geo=dict(x=x, y=y, width=w, height=h))
        cell(root, id=vid + "-a", value="<br>".join(attrs), style=TXT, vertex=1, parent=vid,
             geo=dict(y=55, width=w, height=ha))
        cell(root, id=vid + "-s", value="", style=SEP, vertex=1, parent=vid, geo=dict(y=55 + ha, width=w, height=8))
        cell(root, id=vid + "-m", value="<br>".join(ops), style=TXT, vertex=1, parent=vid,
             geo=dict(y=55 + ha + 8, width=w, height=hm))
        st = EDGE + f"exitX={ex[0]};exitY={ex[1]};exitDx=0;exitDy=0;entryX={en[0]};entryY={en[1]};entryDx=0;entryDy=0;"
        _, g = cell(root, id=vid + "-e", value="«view»", style=st, edge=1, parent=1, source=vid, target=target,
                    geo=dict(relative=1))
        if bx is not None:
            # bx = satu x belok (y ikut titik keluar lalu titik masuk) atau daftar titik; "s" = y titik keluar
            tgt = root.find(f"mxCell[@id='{target}']/mxGeometry")
            sy = y + h * ex[1]
            ty = float(tgt.get("y")) + float(tgt.get("height")) * en[1]
            pts = [(bx, sy), (bx, ty)] if not isinstance(bx, list) else [(px, sy if py == "s" else py) for px, py in bx]
            arr = ET.SubElement(g, "Array", {"as": "points"})
            for px, py in pts:
                ET.SubElement(arr, "mxPoint", {"x": str(px), "y": str(py)})
        model.set("pageHeight", str(int(max(float(model.get("pageHeight")), y + h + 40))))
        model.set("pageWidth", str(int(max(float(model.get("pageWidth")), x + w + 40))))
    m = diagrams["prk-dcd-notes"].find("mxGraphModel")
    root = m.find("root")
    maxy = max(float(c.find("mxGeometry").get("y", 0)) + float(c.find("mxGeometry").get("height", 0))
               for c in root if c.find("mxGeometry") is not None and c.get("vertex") == "1")
    cell(root, id="prk-dcd-notes-view", value=NOTE,
         style="shape=note;whiteSpace=wrap;html=1;size=14;align=left;verticalAlign=top;spacingLeft=6;spacingTop=4;"
               "fontSize=11;fillColor=#FFF2CC;strokeColor=#D6B656;",
         vertex=1, parent=1, geo=dict(x=40, y=maxy + 20, width=1300, height=110))
    m.set("pageHeight", str(int(max(float(m.get("pageHeight")), maxy + 170))))
    ET.indent(tree, "  ")
    tree.write(path, encoding="utf-8", xml_declaration=False)
    print("OK", path)


if __name__ == "__main__":
    main(sys.argv[1])
