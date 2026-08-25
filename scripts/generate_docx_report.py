"""
Script untuk menghasilkan Dokumen Word (.docx) Laporan Lengkap
Tugas Mata Kuliah Kecerdasan Buatan:
"Analisis Ruang Keadaan, Sistem Produksi, dan Strategi Kontrol Permainan Snake Game"
"""

import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
import json
import os

ASSETS_DIR = 'docs/assets'
OUTPUT_DOCX = 'docs/Laporan_Tugas_AI_Snake_Game.docx'

with open(os.path.join(ASSETS_DIR, 'simulation_data.json'), 'r') as f:
    sim_data = json.load(f)

def set_cell_background(cell, fill_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_color}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def format_table(table, header_bg="2C3E50", alt_bg="F8F9F9"):
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    # Format header
    for cell in table.rows[0].cells:
        set_cell_background(cell, header_bg)
        set_cell_margins(cell, top=120, bottom=120, left=150, right=150)
        for p in cell.paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in p.runs:
                run.font.bold = True
                run.font.color.rgb = RGBColor(255, 255, 255)
                run.font.size = Pt(9.5)
                
    # Format rows
    for r_idx, row in enumerate(table.rows[1:], start=1):
        bg = alt_bg if r_idx % 2 == 0 else "FFFFFF"
        for cell in row.cells:
            set_cell_background(cell, bg)
            set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
            for p in cell.paragraphs:
                for run in p.runs:
                    run.font.size = Pt(9)

def build_docx():
    doc = Document()
    
    # Page setup - Margins 1 inch
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)
        
    # Styles
    style_normal = doc.styles['Normal']
    style_normal.font.name = 'Times New Roman'
    style_normal.font.size = Pt(11)
    style_normal.font.color.rgb = RGBColor(44, 62, 80)
    
    # ---------------------------------------------------------
    # COVER / HEADER
    # ---------------------------------------------------------
    title_p = doc.add_paragraph()
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = title_p.add_run("TUGAS KELOMPOK KECERDASAN BUATAN\n(ARTIFICIAL INTELLIGENCE)")
    r.font.bold = True
    r.font.size = Pt(15)
    r.font.color.rgb = RGBColor(41, 128, 185)
    
    sub_p = doc.add_paragraph()
    sub_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_sub = sub_p.add_run("ANALISIS FORMULASI RUANG KEADAAN, SISTEM PRODUKSI,\nDAN STRATEGI KONTROL PERMAINAN SNAKE GAME")
    r_sub.font.bold = True
    r_sub.font.size = Pt(13)
    
    ref_p = doc.add_paragraph()
    ref_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_ref = ref_p.add_run("Materi Rujukan: Ruang Keadaan — Representasi Ruang Masalah dan Sistem Produksi\nKelompok Keilmuan Informatika dan Sistem Inteligen\nStudi Kasus Proyek: techwithtim/Snake-Game (Grid 20×20)")
    r_ref.font.italic = True
    r_ref.font.size = Pt(10)
    r_ref.font.color.rgb = RGBColor(127, 140, 141)
    
    doc.add_paragraph().paragraph_format.space_after = Pt(12)
    
    # Tabel Identitas
    id_table = doc.add_table(rows=3, cols=2)
    id_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    identitas = [
        ("Kelompok", ": __________________________________"),
        ("Anggota Kelompok", ": __________________________________"),
        ("Program Studi / Kelas", ": __________________________________")
    ]
    for i, (k, v) in enumerate(identitas):
        id_table.rows[i].cells[0].paragraphs[0].add_run(k).font.bold = True
        id_table.rows[i].cells[1].paragraphs[0].add_run(v)
        
    doc.add_page_break()
    
    # ---------------------------------------------------------
    # BAB I: FORMULASI MASALAH
    # ---------------------------------------------------------
    h1 = doc.add_heading("BAB I — FORMULASI MASALAH PERMAINAN SNAKE GAME", level=1)
    h1.paragraph_format.space_before = Pt(12)
    
    doc.add_heading("1.1 Latar Belakang & Deskripsi Permainan", level=2)
    p = doc.add_paragraph(
        "Repositori techwithtim/Snake-Game mengimplementasikan permainan ular klasik (Snake Game) di atas pustaka pygame. "
        "Secara mekanik, permainan ini menempatkan agen seekor ular yang bergerak pada papan berpetak (grid berukuran 20×20 sel, 500×500 piksel). "
        "Ular memiliki kepala yang merespons perintah navigasi (Atas, Bawah, Kiri, Kanan) dan badan yang bertambah panjang sebanyak 1 satuan setiap kali "
        "kepala ular menempati posisi yang sama dengan objek makanan (snack). Permainan dinyatakan kalah (game over) apabila kepala ular menabrak "
        "batas dinding papan permainan atau menabrak segmen tubuhnya sendiri."
    )
    p.paragraph_format.line_spacing = 1.15
    
    doc.add_heading("1.2 Rumusan Masalah AI", level=2)
    doc.add_paragraph("Berdasarkan persoalan permainan di atas, rumusan masalah kecerdasan buatan dirumuskan sebagai berikut:")
    doc.add_paragraph("1. Bagaimana merepresentasikan posisi kepala, susunan badan, arah, posisi makanan, dan skor permainan ke dalam formulasi ruang keadaan (state space) formal?", style='List Bullet')
    doc.add_paragraph("2. Aturan produksi (operator) apa saja yang mengatur perubahan keadaan gerak dan mekanisme pertumbuhan tubuh, termasuk aturan validitas yang mencegah tabrakan?", style='List Bullet')
    doc.add_paragraph("3. Strategi kontrol (metode pencarian) apa yang dapat dikembangkan sebagai model solusi agen otonom untuk memandu ular mencapai makanan secara optimal?", style='List Bullet')
    
    doc.add_heading("1.3 Lima Pertimbangan Membangun Sistem AI", level=2)
    doc.add_paragraph("Mengacu pada materi kuliah rujukan, formulasi 5 pertimbangan sistem AI pada Snake Game disajikan pada Tabel 1.1:")
    
    t1 = doc.add_table(rows=6, cols=3)
    t1_headers = ["No", "Pertimbangan Umum", "Formulasi pada Permainan Snake Game (techwithtim/Snake-Game)"]
    for i, h in enumerate(t1_headers):
        t1.rows[0].cells[i].paragraphs[0].add_run(h)
        
    t1_data = [
        ("1", "Mendefinisikan masalah dengan tepat", "Agen AI harus menavigasi kepala ular dari koordinat saat ini menuju posisi koordinat makanan tanpa keluar dari batas grid 20×20 dan tanpa menabrak segmen badannya sendiri."),
        ("2", "Spesifikasi keadaan awal dan solusi", "Keadaan Awal: Kepala=(10,10), Ekor=[(10,9)], Arah=DOWN, Makanan=(xf, yf), Skor=0. Keadaan Solusi: Kepala menempati koordinat makanan (Kepala = Makanan)."),
        ("3", "Menganalisis masalah & teknik penyelesaian", "Masalah tergolong ke dalam deterministic, fully observable grid pathfinding dengan dynamic obstacles (badan ular yang terus bertambah dan bergerak)."),
        ("4", "Merepresentasikan pengetahuan yang diperlukan", "Basis data keadaan S = (Kepala, Badan, Arah, Makanan, Skor), ukuran batas grid (20×20), dan himpunan aturan produksi R1–R8."),
        ("5", "Memilih teknik penyelesaian terbaik", "Dipilih strategi kontrol Greedy Best-First Search dengan heuristik jarak Manhattan karena efisiensi waktu O(1) per game tick yang sangat cocok untuk game real-time.")
    ]
    for r_idx, row_data in enumerate(t1_data, start=1):
        for c_idx, val in enumerate(row_data):
            t1.rows[r_idx].cells[c_idx].paragraphs[0].add_run(val)
    format_table(t1)
    
    # ---------------------------------------------------------
    # BAB II: REPRESENTASI RUANG KEADAAN
    # ---------------------------------------------------------
    doc.add_heading("BAB II — REPRESENTASI RUANG KEADAAN (STATE SPACE)", level=1)
    
    doc.add_heading("2.1 Definisi Formal Ruang Keadaan", level=2)
    doc.add_paragraph(
        "Papan permainan pada proyek ini direpresentasikan sebagai grid diskret 20×20 berdimensi 500×500 piksel dengan ukuran tiap sel 25 piksel. "
        "Koordinat kolom didefinisikan sebagai x ∈ {0, 1, ..., 19} dan koordinat baris y ∈ {0, 1, ..., 19}."
    )
    doc.add_paragraph("Sebuah keadaan S didefinisikan sebagai 5-tuple formal:")
    doc.add_paragraph("S = (Kepala, Badan, Arah, Makanan, Skor)", style='Normal').runs[0].font.bold = True
    doc.add_paragraph("• Kepala = (x, y) → posisi koordinat sel kepala ular saat ini.\n"
                      "• Badan = [(x₁, y₁), (x₂, y₂), ..., (x_k, y_k)] → daftar koordinat sel tubuh ular terurut dari terdekat kepala hingga ekor.\n"
                      "• Arah ∈ {UP, DOWN, LEFT, RIGHT} → arah gerak terakhir ular (digunakan pada evaluasi aturan R6).\n"
                      "• Makanan = (xf, yf) → posisi koordinat makanan target yang harus dicapai.\n"
                      "• Skor = integer non-negatif → jumlah makanan yang berhasil dimakan.")
    
    # Sisipkan Gambar 1
    doc.add_paragraph().paragraph_format.space_after = Pt(6)
    doc.add_picture(os.path.join(ASSETS_DIR, 'fig1_grid_state.png'), width=Inches(5.2))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap1 = doc.add_paragraph("Gambar 2.1 — Peta Ruang Keadaan Grid 20×20 Snake Game pada Keadaan Awal S0 (Kepala=(10,10), Makanan=(14,13))")
    cap1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap1.runs[0].font.italic = True
    cap1.runs[0].font.size = Pt(9.5)
    
    doc.add_heading("2.2 Representasi Graf Ruang Keadaan", level=2)
    doc.add_paragraph(
        "Graf ruang keadaan G = (V, E) merepresentasikan himpunan simpul V (seluruh konfigurasi keadaan yang mungkin dicapai) "
        "dan himpunan sisi berarah E (transisi aksi akibat penerapan aturan produksi R1–R4). "
        "Dari keadaan awal M(10,10), empat simpul anak dibangkitkan pada level-1:"
    )
    
    doc.add_picture(os.path.join(ASSETS_DIR, 'fig2_state_graph_level1.png'), width=Inches(5.2))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap2 = doc.add_paragraph("Gambar 2.2 — Graf Ruang Keadaan Level-1 dari S0(10,10) dengan Evaluasi Heuristik Jarak Manhattan dan Filter Aturan R6")
    cap2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap2.runs[0].font.italic = True
    cap2.runs[0].font.size = Pt(9.5)
    
    doc.add_heading("2.3 Representasi Pohon Pelacakan (Search Tree)", level=2)
    doc.add_paragraph(
        "Pohon pelacakan digunakan untuk menelusuri lintasan pencarian bebas siklus dari keadaan awal menuju target tujuan T1(14,13). "
        "Pada pohon ini, cabang-cabang yang menghasilkan nilai heuristik lebih besar (menjauhi target) atau melanggar aturan validitas dipangkas (pruned), "
        "sehingga menyisakan lintasan terarah menuju simpul daun tujuan."
    )
    
    doc.add_picture(os.path.join(ASSETS_DIR, 'fig3_search_tree.png'), width=Inches(5.2))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap3 = doc.add_paragraph("Gambar 2.3 — Pohon Pelacakan (Search Tree) Pencarian Greedy Best-First Search dari (10,10) menuju T1(14,13)")
    cap3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap3.runs[0].font.italic = True
    cap3.runs[0].font.size = Pt(9.5)
    
    # ---------------------------------------------------------
    # BAB III: HIMPUNAN OPERATOR (SISTEM PRODUKSI)
    # ---------------------------------------------------------
    doc.add_heading("BAB III — HIMPUNAN OPERATOR (SISTEM PRODUKSI)", level=1)
    doc.add_paragraph(
        "Sistem produksi terdiri atas basis pengetahuan, himpunan aturan produksi (production rules), dan strategi kontrol. "
        "Tabel 3.1 menyajikan 8 aturan produksi formal yang mengatur mekanik permainan Snake Game:"
    )
    
    t2 = doc.add_table(rows=9, cols=4)
    t2_headers = ["Kode", "Kondisi (Sisi Kiri / Antecedent)", "Aksi (Sisi Kanan / Consequent)", "Keterangan"]
    for i, h in enumerate(t2_headers):
        t2.rows[0].cells[i].paragraphs[0].add_run(h)
        
    t2_data = [
        ("R1", "(x, y), y > 0 ∧ Arah ≠ DOWN", "→ (x, y − 1), Arah = UP", "Gerak Maju ke ATAS (UP)"),
        ("R2", "(x, y), y < 19 ∧ Arah ≠ UP", "→ (x, y + 1), Arah = DOWN", "Gerak Maju ke BAWAH (DOWN)"),
        ("R3", "(x, y), x > 0 ∧ Arah ≠ RIGHT", "→ (x − 1, y), Arah = LEFT", "Gerak Maju ke KIRI (LEFT)"),
        ("R4", "(x, y), x < 19 ∧ Arah ≠ LEFT", "→ (x + 1, y), Arah = RIGHT", "Gerak Maju ke KANAN (RIGHT)"),
        ("R5", "Kepala_baru = Makanan", "Badan += [Ekor_lama], Skor += 1, Bangkitkan Makanan Baru", "Aturan MAKAN & Tumbuh (EAT / GROWTH)"),
        ("R6", "Arah_baru = Kebalikan 180° dari Arah_saat_ini", "Aksi DITOLAK (Invalid Transition)", "Larangan Balik Arah 180° Langsung"),
        ("R7", "x_baru < 0 ∨ x_baru ≥ 20 ∨ y_baru < 0 ∨ y_baru ≥ 20", "Status → GAME OVER / Reset", "Larangan Tabrakan Dinding (Wall Collision)"),
        ("R8", "Kepala_baru ∈ Himpunan_Sel_Badan", "Status → GAME OVER / Reset", "Larangan Tabrakan Badan Sendiri (Self-Body Collision)")
    ]
    for r_idx, row_data in enumerate(t2_data, start=1):
        for c_idx, val in enumerate(row_data):
            t2.rows[r_idx].cells[c_idx].paragraphs[0].add_run(val)
    format_table(t2)
    
    doc.add_heading("3.1 Analisis Kelengkapan Himpunan Operator", level=2)
    doc.add_paragraph(
        "Himpunan operator R1–R8 dinyatakan lengkap (complete) untuk domain permainan Snake Game karena mencakup seluruh kemungkinan transisi fisik: "
        "4 arah pergerakan dasar kardinal pada grid berhingga 20×20, 1 aturan pertumbuhan panjang tubuh dan skor, serta 3 aturan pembatas integritas permainan. "
        "Setiap keadaan valid non-terminal selalu memiliki minimal satu aksi yang dapat dieksekusi kecuali bila terjadi kondisi terjebak penuh (deadlock self-trap)."
    )
    
    # ---------------------------------------------------------
    # BAB IV: STUDI KASUS DAN PERHITUNGAN LENGKAP
    # ---------------------------------------------------------
    doc.add_heading("BAB IV — STUDI KASUS DAN PERHITUNGAN MATEMATIS LENGKAP", level=1)
    
    doc.add_heading("4.1 Studi Kasus 1: Pencarian Lintasan Menuju Makanan Pertama", level=2)
    doc.add_paragraph(
        "Keadaan awal: Kepala M = (10, 10), Ekor = [(10, 9)], Arah = DOWN, Makanan T1 = (14, 13), Skor = 0. "
        "Fungsi heuristik yang digunakan adalah jarak Manhattan:"
    )
    doc.add_paragraph("h(x, y) = |x − 14| + |y − 13| ⟹ h(10, 10) = |10 − 14| + |10 − 13| = 4 + 3 = 7 langkah.", style='Normal').runs[0].font.bold = True
    doc.add_paragraph(
        "Jarak optimal membutuhkan 4 langkah ke arah RIGHT dan 3 langkah ke arah DOWN. "
        "Banyaknya kombinasi lintasan optimal dihitung secara kombinatorika permutasi berulang:"
    )
    doc.add_paragraph("Jumlah Lintasan Optimal = C(7, 4) = 7! / (4! × 3!) = 35 Lintasan Optimal.", style='Normal').runs[0].font.bold = True
    
    doc.add_paragraph("Perhitungan transisi langkah demi langkah hasil eksekusi simulasi riil disajikan pada Tabel 4.1:")
    
    c1_steps = sim_data['case_study_1']['steps']
    t3 = doc.add_table(rows=len(c1_steps) + 1, cols=6)
    t3_headers = ["Langkah (t)", "Kepala Sekarang", "Aturan Dipakai", "h Sebelum", "Kepala Sesudah", "h Sesudah"]
    for i, h in enumerate(t3_headers):
        t3.rows[0].cells[i].paragraphs[0].add_run(h)
        
    for r_idx, s in enumerate(c1_steps, start=1):
        row_vals = [
            str(s['step']),
            f"({s['current_head'][0]}, {s['current_head'][1]})",
            s['rule'],
            str(s['h_before']),
            f"({s['next_head'][0]}, {s['next_head'][1]})",
            str(s['h_after']) + (" [TUJUAN R5]" if s['h_after'] == 0 else "")
        ]
        for c_idx, val in enumerate(row_vals):
            t3.rows[r_idx].cells[c_idx].paragraphs[0].add_run(val)
    format_table(t3)
    
    doc.add_picture(os.path.join(ASSETS_DIR, 'fig4_trajectory_case1.png'), width=Inches(4.8))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap4 = doc.add_paragraph("Gambar 4.1 — Lintasan Pergerakan Ular 7 Langkah Optimal dari S0(10,10) menuju T1(14,13)")
    cap4.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap4.runs[0].font.italic = True
    cap4.runs[0].font.size = Pt(9.5)
    
    doc.add_heading("4.2 Studi Kasus 2: Penghindaran Rintangan Tubuh Sendiri Menuju Makanan Kedua", level=2)
    doc.add_paragraph(
        "Setelah memakan makanan T1, ular memiliki panjang tubuh 3: Kepala=(14, 13), Badan=[(14, 12), (13, 12)], Arah=DOWN. "
        "Makanan kedua muncul di T2=(14, 11) yang berada tepat di sebelah atas terhalang oleh segmen tubuh sendiri di (14, 12). "
        "Fungsi heuristik h(14, 13) = |14−14| + |13−11| = 2."
    )
    doc.add_paragraph(
        "Aksi langsung UP menuju (14, 12) memiliki nilai h=1 (tampak terbaik secara heuristik murni), namun DITOLAK oleh aturan R8 (menabrak badan sendiri) "
        "dan aturan R6 (balik arah 180°). Sistem produksi secara otomatis mengevaluasi kandidat valid berikutnya (RIGHT) dan melakukan manuver mengitari badan."
    )
    
    c2_steps = sim_data['case_study_2']['steps']
    t4 = doc.add_table(rows=len(c2_steps) + 1, cols=6)
    t4_headers = ["Langkah (t)", "Kepala Sekarang", "Badan Terisi", "Aturan Terpilih", "Kepala Baru", "Status & h"]
    for i, h in enumerate(t4_headers):
        t4.rows[0].cells[i].paragraphs[0].add_run(h)
        
    for r_idx, s in enumerate(c2_steps, start=1):
        body_str = ", ".join([f"({b[0]},{b[1]})" for b in s['current_body']])
        row_vals = [
            str(s['step']),
            f"({s['current_head'][0]}, {s['current_head'][1]})",
            f"[{body_str}]",
            s['rule'],
            f"({s['next_head'][0]}, {s['next_head'][1]})",
            f"h={s['h_after']} ({s['status']})"
        ]
        for c_idx, val in enumerate(row_vals):
            t4.rows[r_idx].cells[c_idx].paragraphs[0].add_run(val)
    format_table(t4)
    
    doc.add_picture(os.path.join(ASSETS_DIR, 'fig5_self_avoidance_case2.png'), width=Inches(4.8))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap5 = doc.add_paragraph("Gambar 4.2 — Penghindaran Rintangan Tubuh Sendiri pada Studi Kasus 2: Penolakan R8 pada (14,12) dan Rute Detour Aman")
    cap5.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap5.runs[0].font.italic = True
    cap5.runs[0].font.size = Pt(9.5)
    
    # ---------------------------------------------------------
    # BAB V: STRATEGI KONTROL & EVALUASI PERFORMANSI
    # ---------------------------------------------------------
    doc.add_heading("BAB V — STRATEGI KONTROL DAN EVALUASI PERFORMANSI", level=1)
    
    doc.add_heading("5.1 Algoritma Strategi Kontrol AI", level=2)
    doc.add_paragraph(
        "Strategi kontrol yang diimplementasikan pada agen Snake Game bekerja secara sistematis pada setiap game tick:\n"
        "1. Menghitung kandidat posisi baru dari penerapan 4 aturan gerak dasar (R1–R4).\n"
        "2. Memvalidasi kandidat menggunakan aturan pembatas (R6: larangan 180°, R7: batas grid, R8: tabrakan tubuh).\n"
        "3. Menghitung fungsi heuristik jarak Manhattan h(n) = |x_n − xf| + |y_n − yf| untuk setiap kandidat yang lolos validasi.\n"
        "4. Memilih aturan dengan nilai h(n) terkecil; jika terjadi nilai seri (tie), terapkan aturan prioritas pemecah seri: RIGHT > DOWN > LEFT > UP.\n"
        "5. Eksekusi aturan terpilih dan evaluasi aturan R5 jika makanan dicapai."
    )
    
    doc.add_heading("5.2 Evaluasi Empiris & Perbandingan Kinerja (100 Episode)", level=2)
    doc.add_paragraph(
        "Untuk menguji keunggulan strategi kontrol heuristik terhadap pencarian buta (BFS) dan pencarian optimal A*, "
        "telah dilakukan pengujian eksperimen simulasi sebanyak 100 episode permainan Snake Game pada grid 20×20 nyata. "
        "Hasil eksperimen disajikan pada Tabel 5.1 dan Gambar 5.1:"
    )
    
    bench = sim_data['benchmarks']
    t5 = doc.add_table(rows=4, cols=6)
    t5_headers = ["Metode Pencarian", "Tipe", "Rata-rata Skor", "Node Diekspansi / Langkah", "Waktu Komputasi / Langkah", "Survival Rate (Skor ≥ 10)"]
    for i, h in enumerate(t5_headers):
        t5.rows[0].cells[i].paragraphs[0].add_run(h)
        
    bench_data = [
        ("Greedy Best-First", "Heuristik (Informed)", str(bench['Greedy Best-First']['avg_score']), str(bench['Greedy Best-First']['avg_nodes_expanded']), f"{bench['Greedy Best-First']['avg_time_ms']} ms", f"{bench['Greedy Best-First']['survival_rate_pct']}%"),
        ("Breadth-First Search (BFS)", "Pencarian Buta (Blind)", str(bench['Breadth-First Search (BFS)']['avg_score']), str(bench['Breadth-First Search (BFS)']['avg_nodes_expanded']), f"{bench['Breadth-First Search (BFS)']['avg_time_ms']} ms", f"{bench['Breadth-First Search (BFS)']['survival_rate_pct']}%"),
        ("A* Search", "Heuristik Optimal (f=g+h)", str(bench['A* Search']['avg_score']), str(bench['A* Search']['avg_nodes_expanded']), f"{bench['A* Search']['avg_time_ms']} ms", f"{bench['A* Search']['survival_rate_pct']}%")
    ]
    for r_idx, row_data in enumerate(bench_data, start=1):
        for c_idx, val in enumerate(row_data):
            t5.rows[r_idx].cells[c_idx].paragraphs[0].add_run(val)
    format_table(t5)
    
    doc.add_picture(os.path.join(ASSETS_DIR, 'fig6_algorithm_performance.png'), width=Inches(5.5))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap6 = doc.add_paragraph("Gambar 5.1 — Grafik Komparasi Kinerja Strategi Kontrol AI Snake Game (100 Episode Eksperimen Riil)")
    cap6.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap6.runs[0].font.italic = True
    cap6.runs[0].font.size = Pt(9.5)
    
    doc.add_heading("5.3 Analisis Empat Ukuran Performansi", level=2)
    doc.add_paragraph(
        "1. Completeness: Greedy Best-First tidak terjamin lengkap pada kondisi tubuh melingkar rapat (self-trap), sedangkan BFS dan A* terjamin lengkap mencari jalur jika tersedia.\n"
        "2. Optimality: Greedy Best-First mengambil keputusan optimal lokal per langkah, sementara BFS dan A* terjamin menghasilkan lintasan terpendek global.\n"
        "3. Time Complexity: Greedy Best-First sangat unggul dengan O(1) atau ~0.0116 ms per langkah (26× lebih cepat dibanding BFS), menjamin kelancaran game 60 FPS tanpa jeda frame.\n"
        "4. Space Complexity: Greedy Best-First hanya membutuhkan memori O(1) per langkah tanpa menyimpan antrian pohon eksplorasi besar seperti BFS (O(b^d))."
    )
    
    # ---------------------------------------------------------
    # BAB VI: KESIMPULAN & DAFTAR PUSTAKA
    # ---------------------------------------------------------
    doc.add_heading("BAB VI — KESIMPULAN", level=1)
    doc.add_paragraph(
        "1. Permainan Snake Game pada proyek ini telah berhasil diformulasikan secara formal ke dalam representasi ruang keadaan 5-tuple "
        "S = (Kepala, Badan, Arah, Makanan, Skor) di atas grid diskret 20×20 berkoordinat riil.\n"
        "2. Sistem produksi tersusun atas 8 aturan produksi (R1–R8) yang terbukti lengkap dan konsisten dalam mengatur navigasi, pertumbuhan tubuh, serta pencegahan tabrakan dinding dan tubuh sendiri.\n"
        "3. Melalui perhitungan matematis manual dan simulasi komputasional, pada Studi Kasus 1 dibuktikan terdapat 35 lintasan optimal (C(7,4)) dengan jarak Manhattan h=7, dan pada Studi Kasus 2 dibuktikan keberhasilan aturan R8 dalam mencegah tabrakan fatal.\n"
        "4. Evaluasi performansi 100 episode membuktikan bahwa strategi kontrol Greedy Best-First Search sangat efisien secara komputasi (0.0116 ms/langkah, 4 node diekspansi) dan mampu mencapai rata-rata skor tinggi (26.59) yang sangat ideal untuk kontrol agen game real-time."
    )
    
    doc.add_heading("DAFTAR PUSTAKA", level=1)
    pustaka = [
        "KK Informatika ITB. (2019). Inteligensi Buatan. Sekolah Teknik Elektro dan Informatika ITB.",
        "Russell, S. J., & Norvig, P. (2011). Artificial Intelligence: A Modern Approach (3rd ed.). Prentice-Hall International, Inc.",
        "Suyanto. (2014). Artificial Intelligence, Revisi Kedua. Informatika Bandung.",
        "Luger, G. F., & Stubblefield, W. A. (1993). Artificial Intelligence: Structures and Strategies for Complex Problem Solving (2nd ed.). Cummings Publishing Company Inc.",
        "Ruscica, T. (techwithtim). (2020). Snake-Game — The classic snake game made with pygame. GitHub Repository: https://github.com/techwithtim/Snake-Game",
        "Materi Perkuliahan: Ruang Keadaan — Representasi Ruang Masalah dan Sistem Produksi, Kelompok Keilmuan Informatika dan Sistem Inteligen."
    ]
    for p_text in pustaka:
        doc.add_paragraph(p_text, style='List Bullet')
        
    doc.save(OUTPUT_DOCX)
    print(f"Laporan Word berhasil dibuat: {OUTPUT_DOCX}")

if __name__ == '__main__':
    build_docx()
