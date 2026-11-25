#!/usr/bin/env python3
"""Package diagram addon dan gambar metode Water-Scrum-Fall modul Pelaksanaan Praktikum.

Pakai: python3 -I package_metode.py PACKAGE.drawio METODE.drawio
Gaya polos hitam-putih, Times New Roman (CLAUDE.md bagian 5). ID berprefiks prk-.
Isi package mengikuti kontrak-core.md bagian 1 dan I-7 (depends labfik_core, labfik_sdm, survey).
"""
import sys
from xml.sax.saxutils import escape

F = 'fontFamily=Times New Roman;'
W = 'fillColor=#FFFFFF;strokeColor=#000000;' + F


def q(s):
    return escape(s, {'"': '&quot;'})


class Page:
    def __init__(self, pid, name, w, h):
        self.pid, self.name, self.w, self.h, self.c = pid, name, w, h, []

    def box(self, i, style, x, y, w, h, value='', parent='1'):
        self.c.append(f'<mxCell id="{self.pid}-{i}" parent="{parent}" style="{style}" value="{q(value)}" vertex="1">'
                      f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')

    def edge(self, i, a, b, style, value='', pts=(), off=None):
        arr = f'<mxPoint as="offset" x="{off[0]}" y="{off[1]}"/>' if off else ''
        if pts:
            arr += '<Array as="points">' + ''.join(f'<mxPoint x="{x}" y="{y}"/>' for x, y in pts) + '</Array>'
        self.c.append(f'<mxCell id="{self.pid}-{i}" edge="1" parent="1" source="{self.pid}-{a}" target="{self.pid}-{b}" '
                      f'style="{style}" value="{q(value)}"><mxGeometry relative="1" as="geometry">{arr}</mxGeometry></mxCell>')

    def xml(self):
        return (f'<diagram id="{self.pid}" name="{q(self.name)}"><mxGraphModel dx="1200" dy="800" grid="1" gridSize="10" '
                f'guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="{self.w}" '
                f'pageHeight="{self.h}" math="0" shadow="0"><root><mxCell id="0"/><mxCell id="1" parent="0"/>'
                + ''.join(self.c) + '</root></mxGraphModel></diagram>')


def notes(pid, name, title, items):
    p = Page(pid, name, 980, 400)
    p.box('title', 'text;html=1;fontSize=16;fontStyle=1;align=left;verticalAlign=middle;' + F, 40, 10, 900, 36, title)
    y = 56
    for k, (t, h) in enumerate(items):
        p.box(f'n{k}', 'shape=note;whiteSpace=wrap;html=1;size=14;align=left;verticalAlign=top;spacingLeft=6;spacingTop=4;'
              'fontSize=11;fillColor=#FFF2CC;strokeColor=#D6B656;' + F, 40, y, 900, h, t)
        y += h + 14
    return p


def package():
    p = Page('prk-pkg1', 'Package TO-BE (1-1) - Addon Modul Pelaksanaan Praktikum', 940, 540)
    fol = ('shape=folder;tabWidth=110;tabHeight=18;tabPosition=left;html=1;whiteSpace=wrap;verticalAlign=top;align=left;'
           'spacingLeft=10;spacingTop=20;spacingRight=8;fontSize=12;') + W
    dep = ('endArrow=open;endSize=12;dashed=1;html=1;strokeColor=#000000;fontSize=11;labelBackgroundColor=#FFFFFF;'
           'edgeStyle=orthogonalEdgeStyle;rounded=0;') + F
    p.box('prk', fol, 260, 20, 380, 150,
          '<b>labfik_praktikum</b><br>Pelaksanaan Praktikum (PKG-15 sampai PKG-20)<br>• Impor jadwal dan penetapan jadwal<br>'
          '• Pengajuan pemakaian lab dan perubahan sesi<br>• Versi modul dan pemeriksaan kesiapan<br>'
          '• Jurnal sesi dan penilaian kelas<br>• Survei kepuasan, evaluasi, dan status monev')
    p.box('srv', fol, 20, 270, 190, 90, '«Odoo»<br><b>survey</b><br>Formulir, respons, dan rekap survei')
    p.box('core', fol, 280, 250, 340, 130,
          '«Core»<br><b>labfik_core</b><br>• Personel (hr.employee), jabatan (hr.job), ruang, periode, alat, bahan<br>'
          '• Mata kuliah, kelas, dan sesi (diusulkan modul ini)<br>• Mixin: approval, evidence, criteria')
    p.box('sdm', fol, 730, 270, 190, 90, '<b>labfik_sdm</b><br>SDM dan Kompetensi<br>• Penugasan asisten dan laboran')
    p.box('hr', fol, 280, 450, 150, 75, '«Odoo»<br><b>hr</b><br>Karyawan dan jabatan')
    p.box('mail', fol, 470, 450, 150, 75, '«Odoo»<br><b>mail</b><br>Riwayat dan notifikasi')
    L = '«depends»'
    p.edge('d1', 'prk', 'srv', dep + 'exitX=0.1;exitY=1;exitDx=0;exitDy=0;entryX=0.29;entryY=0;entryDx=0;entryDy=0;', L)
    p.edge('d2', 'prk', 'core', dep + 'exitX=0.2237;exitY=1;exitDx=0;exitDy=0;entryX=0.1912;entryY=0;entryDx=0;entryDy=0;', L)
    p.edge('d3', 'prk', 'sdm', dep + 'exitX=0.9;exitY=1;exitDx=0;exitDy=0;entryX=0.29;entryY=0;entryDx=0;entryDy=0;', L)
    p.edge('d4', 'sdm', 'core', dep + 'exitX=0;exitY=0.5;exitDx=0;exitDy=0;entryX=1;entryY=0.5;entryDx=0;entryDy=0;', L)
    p.edge('d5', 'core', 'hr', dep + 'exitX=0.1912;exitY=1;exitDx=0;exitDy=0;entryX=0.4333;entryY=0;entryDx=0;entryDy=0;', L)
    p.edge('d6', 'core', 'mail', dep + 'exitX=0.75;exitY=1;exitDx=0;exitDy=0;entryX=0.4333;entryY=0;entryDx=0;entryDy=0;', L)
    n = notes('prk-pkg-notes', 'Catatan Package TO-BE (bahan kerja)', 'Catatan package diagram (bahan kerja, tidak disisipkan ke naskah)', [
        ('<b>Notasi</b> (UML package diagram)<br>• Folder = package (addon Odoo). «Odoo» = addon bawaan Odoo 17 CE; «Core» = master dan mixin bersama proyek; '
         'tanpa stereotype = addon modul fungsional.<br>• Panah putus-putus berkepala terbuka «depends» = dependency, sama dengan isi depends pada manifest addon.', 80),
        ('<b>Sumber</b><br>• kontrak-core.md bagian 1 (susunan addon) dan I-7 (arah dependensi Praktikum ke SDM); CLAUDE.md bagian 6. Draf 24 Nov 2026 · Herrens<br>'
         '• Pola gambar mengikuti package diagram Tata Kelola (Gambar 2.1 proposal Febriyan).', 70),
        ('<b>Isu terbuka</b><br>• Penempatan Core di addon terpisah labfik_core masih [KONFIRMASI kelompok] (sama dengan Tata Kelola).', 50)])
    return [p, n]


def metode():
    p = Page('prk-mtd1', 'Metode (1-1) - Tahapan Water-Scrum-Fall', 1000, 520)
    lane = 'swimlane;startSize=34;html=1;whiteSpace=wrap;fontSize=13;fontStyle=1;horizontal=1;' + W
    act = 'rounded=1;arcSize=30;whiteSpace=wrap;html=1;fontSize=12;spacingLeft=6;spacingRight=6;' + W
    fl = 'endArrow=open;endSize=8;html=1;strokeColor=#000000;fontSize=11;edgeStyle=orthogonalEdgeStyle;rounded=0;labelBackgroundColor=#FFFFFF;' + F
    p.box('l1', lane, 20, 20, 270, 480, 'Water (analisis dan perancangan)')
    p.box('l2', lane, 290, 20, 420, 480, 'Scrum (empat sprint, masing-masing satu bulan)')
    p.box('l3', lane, 710, 20, 270, 480, 'Fall (pengujian akhir dan rilis)')
    p.box('s', 'ellipse;html=1;fillColor=#000000;strokeColor=#000000;', 145, 70, 20, 20)
    for k, t in enumerate(['Mengumpulkan data (studi dokumen dan wawancara)', 'Menganalisis indikator dan kebutuhan',
                           'Merancang sistem (UML dan wireframe)', 'Menyusun product backlog']):
        p.box(f'w{k}', act, 40, 120 + 90 * k, 230, 50, t)
    X = 330
    for k, t in enumerate(['Sprint planning', 'Menyesuaikan desain', 'Mengimplementasikan', 'Menguji black box']):
        p.box(f'c{k}', act, X, 130 + 85 * k, 150, 46, t)
    p.box('m', 'rhombus;html=1;' + W, 388, 66, 34, 34)
    p.box('c4', act, 530, 385, 150, 46, 'Sprint review')
    p.box('c5', act, 530, 300, 150, 46, 'Sprint retrospective')
    p.box('d', 'rhombus;html=1;' + W, 585, 205, 40, 40)
    for k, t in enumerate(['Menguji kecocokan status monev dan UAT', 'Menyelesaikan laporan', 'Menyerahkan addon']):
        p.box(f'f{k}', act, 745, 200 + 90 * k, 200, 50, t)
    p.box('e', 'ellipse;shape=endState;html=1;fillColor=#000000;strokeColor=#000000;', 833, 456, 24, 24)
    V = 'exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0.5;entryY=0;entryDx=0;entryDy=0;'
    p.edge('e1', 's', 'w0', fl + V)
    for k in range(3):
        p.edge(f'ew{k}', f'w{k}', f'w{k+1}', fl + V)
    p.edge('e2', 'w3', 'm', fl + 'exitX=1;exitY=0.5;exitDx=0;exitDy=0;entryX=0;entryY=0.5;entryDx=0;entryDy=0;', '', [(310, 415), (310, 83)])
    p.edge('em', 'm', 'c0', fl + V)
    for k in range(3):
        p.edge(f'ec{k}', f'c{k}', f'c{k+1}', fl + V)
    p.edge('e3', 'c3', 'c4', fl + 'exitX=1;exitY=0.5;exitDx=0;exitDy=0;entryX=0;entryY=0.5;entryDx=0;entryDy=0;')
    U = 'exitX=0.5;exitY=0;exitDx=0;exitDy=0;entryX=0.5;entryY=1;entryDx=0;entryDy=0;'
    p.edge('e4', 'c4', 'c5', fl + U)
    p.edge('e5', 'c5', 'd', fl + U)
    p.edge('e6', 'd', 'm', fl + 'exitX=0.5;exitY=0;exitDx=0;exitDy=0;entryX=1;entryY=0.5;entryDx=0;entryDy=0;', '[masih ada sprint]', [(605, 83)], (10, 52))
    p.edge('e7', 'd', 'f0', fl + 'exitX=1;exitY=0.5;exitDx=0;exitDy=0;entryX=0;entryY=0.5;entryDx=0;entryDy=0;', '[selesai]')
    p.edge('ef0', 'f0', 'f1', fl + V)
    p.edge('ef1', 'f1', 'f2', fl + V)
    p.edge('e8', 'f2', 'e', fl + V)
    n = notes('prk-mtd-notes', 'Catatan Metode (bahan kerja)', 'Catatan gambar metode (bahan kerja, tidak disisipkan ke naskah)', [
        ('<b>Sumber</b><br>• Water-Scrum-Fall: Setyoko, Raharjo, dan Fitriani (2024). Kegiatan disesuaikan dengan Tabel 1.1 Jadwal Kegiatan. Draf 24 Nov 2026 · Herrens<br>'
         '• Digambar ulang dengan notasi activity diagram; gambar pada proposal Febriyan tidak disalin.', 70)])
    return [p, n]


def write(path, pages):
    open(path, 'w', encoding='utf-8').write('<mxfile host="app.diagrams.net">' + ''.join(x.xml() for x in pages) + '</mxfile>\n')


if __name__ == '__main__':
    write(sys.argv[1], package())
    write(sys.argv[2], metode())
