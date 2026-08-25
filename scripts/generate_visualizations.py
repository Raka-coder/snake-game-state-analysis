"""
Generator Visualisasi Diagram & Grafik Analisis AI Snake Game
Materi: Ruang Keadaan, Sistem Produksi & Strategi Kontrol
Output: Gambar berkualitas tinggi (300 DPI) di direktori docs/assets/
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import networkx as nx
import numpy as np
import json
import os

# Konfigurasi gaya visualisasi
plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['figure.autolayout'] = True

ASSETS_DIR = 'docs/assets'
os.makedirs(ASSETS_DIR, exist_ok=True)

# Baca data simulasi jika ada
with open(os.path.join(ASSETS_DIR, 'simulation_data.json'), 'r') as f:
    sim_data = json.load(f)

# -------------------------------------------------------------
# Gambar 1: Representasi Grid Papan 20x20 Snake Game (Keadaan Awal)
# -------------------------------------------------------------
def plot_figure_1():
    fig, ax = plt.subplots(figsize=(9.5, 9.5), dpi=300)
    ax.set_xlim(-0.5, 19.5)
    ax.set_ylim(19.5, -0.5)  # Invert y agar (0,0) di kiri atas sesuai pygame
    
    # Background grid
    ax.set_facecolor('#F8FAFC')
    
    # Gambar grid garis
    for i in range(21):
        lw = 1.6 if i % 5 == 0 else 0.8
        col = '#94A3B8' if i % 5 == 0 else '#E2E8F0'
        ax.axhline(i - 0.5, color=col, lw=lw, zorder=1)
        ax.axvline(i - 0.5, color=col, lw=lw, zorder=1)
        
    ax.set_xticks(range(20))
    ax.set_yticks(range(20))
    ax.tick_params(colors='#334155', labelsize=8.5)
    ax.set_xlabel('Koordinat Kolom X (0 s.d. 19)', fontsize=11, fontweight='bold', color='#1E293B', labelpad=8)
    ax.set_ylabel('Koordinat Baris Y (0 s.d. 19)', fontsize=11, fontweight='bold', color='#1E293B', labelpad=8)
    ax.set_title('Gambar 1: Ruang Keadaan Papan Permainan Snake Game (20×20)\nKeadaan Awal S0: Kepala=(10,10), Ekor=[(10,9)], Arah=DOWN, Makanan T1=(14,13)', 
                 fontsize=12, fontweight='bold', color='#0F172A', pad=15)
    
    # 1. Gambar Ekor Ular (10, 9)
    rect_tail = patches.FancyBboxPatch((9.6, 8.6), 0.8, 0.8, boxstyle="round,pad=0.04",
                                       facecolor='#EA580C', edgecolor='#9A3412', lw=2, zorder=3)
    ax.add_patch(rect_tail)
    ax.text(10, 9, 'T', ha='center', va='center', color='white', fontsize=11, fontweight='bold', zorder=4)
    
    # Callout untuk Ekor
    ax.annotate('SEGMEN EKOR\nPosisi: (10, 9)\nPanjang Awal = 2', 
                xy=(9.6, 9), xytext=(5.2, 7.8),
                arrowprops=dict(arrowstyle='->', color='#EA580C', lw=1.8, connectionstyle="arc3,rad=0.15"),
                bbox=dict(boxstyle='round,pad=0.5', facecolor='#FFEDD5', edgecolor='#EA580C', lw=1.5),
                fontsize=8.5, fontweight='bold', color='#9A3412', zorder=5)
    
    # 2. Gambar Kepala Ular (10, 10)
    rect_head = patches.FancyBboxPatch((9.55, 9.55), 0.9, 0.9, boxstyle="round,pad=0.05",
                                       facecolor='#DC2626', edgecolor='#7F1D1D', lw=2.5, zorder=3)
    ax.add_patch(rect_head)
    # Gambar mata ular kontras
    ax.add_patch(patches.Circle((9.8, 10.18), 0.12, facecolor='white', edgecolor='black', lw=1, zorder=4))
    ax.add_patch(patches.Circle((9.8, 10.18), 0.06, facecolor='black', zorder=5))
    ax.add_patch(patches.Circle((10.2, 10.18), 0.12, facecolor='white', edgecolor='black', lw=1, zorder=4))
    ax.add_patch(patches.Circle((10.2, 10.18), 0.06, facecolor='black', zorder=5))
    ax.text(10, 9.8, 'H', ha='center', va='center', color='white', fontsize=10, fontweight='bold', zorder=4)
    
    # Callout untuk Kepala
    ax.annotate('KEPALA ULAR (M)\nPosisi: (10, 10)\nArah Awal: DOWN (0, 1)', 
                xy=(9.55, 10.3), xytext=(4.5, 11.8),
                arrowprops=dict(arrowstyle='->', color='#DC2626', lw=1.8, connectionstyle="arc3,rad=-0.15"),
                bbox=dict(boxstyle='round,pad=0.5', facecolor='#FEE2E2', edgecolor='#DC2626', lw=1.5),
                fontsize=8.5, fontweight='bold', color='#7F1D1D', zorder=5)
    
    # 3. Gambar Makanan T1 (14, 13)
    # Efek aura pendar makanan
    ax.add_patch(patches.Circle((14, 13), 0.6, facecolor='#DCFCE7', edgecolor='none', zorder=2))
    circle_food = patches.Circle((14, 13), 0.44, facecolor='#16A34A', edgecolor='#14532D', lw=2.2, zorder=3)
    ax.add_patch(circle_food)
    ax.text(14, 13, '★', ha='center', va='center', color='white', fontsize=12, fontweight='bold', zorder=4)
    
    # Callout untuk Makanan
    ax.annotate('MAKANAN TARGET (T1)\nPosisi: (14, 13)\nh(S0) = 7 Langkah', 
                xy=(14.45, 13), xytext=(15.8, 14.8),
                arrowprops=dict(arrowstyle='->', color='#16A34A', lw=1.8, connectionstyle="arc3,rad=0.15"),
                bbox=dict(boxstyle='round,pad=0.5', facecolor='#DCFCE7', edgecolor='#16A34A', lw=1.5),
                fontsize=8.5, fontweight='bold', color='#14532D', zorder=5)
    
    # 4. Gambar Lintasan Heuristik Optimal 7 Langkah
    traj_points = [(10, 10), (11, 10), (12, 10), (13, 10), (14, 10), (14, 11), (14, 12), (14, 13)]
    for i in range(len(traj_points) - 1):
        p1 = traj_points[i]
        p2 = traj_points[i+1]
        ax.annotate('', xy=p2, xytext=p1,
                    arrowprops=dict(arrowstyle='->', color='#2563EB', lw=2.4, ls='--', mutation_scale=12), zorder=2)
        if i > 0:
            ax.add_patch(patches.Circle(p1, 0.22, facecolor='#2563EB', edgecolor='white', lw=1.2, zorder=3))
            ax.text(p1[0], p1[1], f"t{i}", color='white', fontsize=6.5, fontweight='bold', ha='center', va='center', zorder=4)

    # Info Badge di Kanan Atas
    info_box = (
        "PARAMETER RIIL GAME:\n"
        "• Ukuran Grid: 20×20 Sel (400 Sel)\n"
        "• Dimensi Papan: 500×500 px (dis=25px)\n"
        "• Jarak Manhattan h = |10-14| + |10-13| = 7\n"
        "• Kombinatorika Jalur C(7,4) = 35 Jalur"
    )
    ax.text(19.2, 0.3, info_box, ha='right', va='top', fontsize=8.2, fontweight='bold', color='#1E293B',
            bbox=dict(boxstyle='round,pad=0.6', facecolor='#F1F5F9', edgecolor='#94A3B8', lw=1.5), zorder=5)

    ax.grid(False)
    plt.tight_layout()
    fig.savefig(os.path.join(ASSETS_DIR, 'fig1_grid_state.png'))
    plt.close()
    print("Fig 1 generated successfully: fig1_grid_state.png")

# -------------------------------------------------------------
# Gambar 2: Graf Ruang Keadaan Level-1 dari Keadaan Awal (10,10)
# -------------------------------------------------------------
def plot_figure_2():
    fig, ax = plt.subplots(figsize=(11, 8.5), dpi=300)
    ax.set_facecolor('#F8FAFC')
    
    # Koordinat Simpul dengan Spacing Lebih Luas & Lapang
    pos = {
        'M': (0, 0),
        'UP': (0, 2.7),
        'DOWN': (0, -2.7),
        'LEFT': (-3.6, 0),
        'RIGHT': (3.6, 0)
    }
    
    node_configs = {
        'M': {
            'title': 'KEADAAN AWAL (S0)',
            'sub': 'Posisi Kepala: (10, 10)\nArah: DOWN | h = 7',
            'badge': 'SIMPUL AKAR',
            'bg': '#1E293B',
            'fg': '#FFFFFF',
            'border': '#0F172A',
            'badge_bg': '#334155',
            'badge_fg': '#FFFFFF'
        },
        'UP': {
            'title': 'SIMPUL ATAS (10, 9)',
            'sub': 'Heuristik h = 8 Langkah\nMelanggar R6 (Balik 180°)',
            'badge': '✕ DITOLAK ATURAN R6',
            'bg': '#FEE2E2',
            'fg': '#7F1D1D',
            'border': '#DC2626',
            'badge_bg': '#DC2626',
            'badge_fg': '#FFFFFF'
        },
        'DOWN': {
            'title': 'SIMPUL BAWAH (10, 11)',
            'sub': 'Heuristik h = 6 Langkah\nLolos Validasi R6-R8',
            'badge': '✓ VALID (Prioritas 2)',
            'bg': '#DCFCE7',
            'fg': '#14532D',
            'border': '#16A34A',
            'badge_bg': '#16A34A',
            'badge_fg': '#FFFFFF'
        },
        'LEFT': {
            'title': 'SIMPUL KIRI (9, 10)',
            'sub': 'Heuristik h = 8 Langkah\nLolos Validasi (Menjauh)',
            'badge': '✓ VALID (Prioritas 3)',
            'bg': '#FEF3C7',
            'fg': '#78350F',
            'border': '#D97706',
            'badge_bg': '#D97706',
            'badge_fg': '#FFFFFF'
        },
        'RIGHT': {
            'title': 'SIMPUL KANAN (11, 10)',
            'sub': 'Heuristik h = 6 Langkah\nPrioritas 1 (Tie-Breaker)',
            'badge': '★ TERPILIH (ATURAN R4)',
            'bg': '#DBEAFE',
            'fg': '#1E3A8A',
            'border': '#2563EB',
            'badge_bg': '#2563EB',
            'badge_fg': '#FFFFFF'
        }
    }
    
    edges = [
        ('M', 'UP', 'Aturan R1 (UP)', '#DC2626', 'dashed'),
        ('M', 'DOWN', 'Aturan R2 (DOWN)', '#16A34A', 'solid'),
        ('M', 'LEFT', 'Aturan R3 (LEFT)', '#D97706', 'solid'),
        ('M', 'RIGHT', 'Aturan R4 (RIGHT)', '#2563EB', 'solid')
    ]
    
    # 1. Gambar Panah Sisi Berarah & Badge Label
    for u, v, label, edge_col, style in edges:
        x1, y1 = pos[u]
        x2, y2 = pos[v]
        dx, dy = x2 - x1, y2 - y1
        
        # Pangkas jarak panah agar tidak masuk ke dalam kotak simpul
        if dx == 0:
            start_y = y1 + (0.75 if dy > 0 else -0.75)
            end_y = y2 - (0.85 if dy > 0 else -0.85)
            start_x, end_x = x1, x2
            mid_x = x1 + 0.95
            mid_y = (y1 + y2) / 2
        else:
            start_x = x1 + (1.25 if dx > 0 else -1.25)
            end_x = x2 - (1.35 if dx > 0 else -1.35)
            start_y, end_y = y1, y2
            mid_x = (x1 + x2) / 2
            mid_y = y1 + 0.35
            
        ax.annotate('', xy=(end_x, end_y), xytext=(start_x, start_y),
                    arrowprops=dict(arrowstyle='-|>', color=edge_col, lw=2.4, ls=style, mutation_scale=18), zorder=2)
        
        ax.text(mid_x, mid_y, label, fontsize=8.5, fontweight='bold', color=edge_col, ha='center', va='center',
                bbox=dict(boxstyle='round,pad=0.35', facecolor='#FFFFFF', edgecolor=edge_col, lw=1.2), zorder=4)
        
    # 2. Gambar Kartu Simpul Modern
    for node_id, (x, y) in pos.items():
        cfg = node_configs[node_id]
        
        card_text = f"{cfg['title']}\n{cfg['sub']}"
        ax.text(x, y, card_text, ha='center', va='center', color=cfg['fg'], fontsize=9, fontweight='bold',
                linespacing=1.35,
                bbox=dict(boxstyle='round,pad=0.7', facecolor=cfg['bg'], edgecolor=cfg['border'], lw=2), zorder=3)
        
        badge_y = y + (0.65 if y >= 0 else -0.65)
        ax.text(x, badge_y, cfg['badge'], ha='center', va='center', color=cfg['badge_fg'], fontsize=7.5, fontweight='bold',
                bbox=dict(boxstyle='round,pad=0.25', facecolor=cfg['badge_bg'], edgecolor='none'), zorder=5)

    ax.set_title('Gambar 2: Graf Ruang Keadaan Level-1 dari Posisi Awal S0(10,10)\nEvaluasi 4 Aturan Produksi (R1-R4), Heuristik Jarak Manhattan h(n), dan Filter Validitas R6', 
                 fontsize=12, fontweight='bold', color='#0F172A', pad=18)
    
    ax.set_xlim(-4.8, 4.8)
    ax.set_ylim(-3.6, 3.6)
    ax.axis('off')
    plt.tight_layout()
    fig.savefig(os.path.join(ASSETS_DIR, 'fig2_state_graph_level1.png'))
    plt.close()
    print("Fig 2 generated successfully: fig2_state_graph_level1.png")

# -------------------------------------------------------------
# Gambar 3: Pohon Pelacakan (Search Tree) Level demi Level
# -------------------------------------------------------------
def plot_figure_3():
    fig, ax = plt.subplots(figsize=(10, 8), dpi=300)
    
    tree_nodes = [
        ('Level 0', 0, 7, '(10,10)', 'h=7 (S0)', '#1E293B'),
        ('Level 1', -1.5, 6, '(9,10)', 'h=8 (Pangkas)', '#94A3B8'),
        ('Level 1', 1.5, 6, '(11,10)', 'h=6 [R4]', '#2563EB'),
        ('Level 2', 0, 5, '(11,11)', 'h=5 (Alt)', '#94A3B8'),
        ('Level 2', 3, 5, '(12,10)', 'h=5 [R4]', '#2563EB'),
        ('Level 3', 3, 4, '(13,10)', 'h=4 [R4]', '#2563EB'),
        ('Level 4', 3, 3, '(14,10)', 'h=3 [R4]', '#2563EB'),
        ('Level 5', 3, 2, '(14,11)', 'h=2 [R2]', '#2563EB'),
        ('Level 6', 3, 1, '(14,12)', 'h=1 [R2]', '#2563EB'),
        ('Level 7', 3, 0, '(14,13)', 'h=0 [GOAL T1!]', '#16A34A')
    ]
    
    edges = [
        ((0, 7), (-1.5, 6), 'R3 (LEFT)', 'dashed', '#DC2626'),
        ((0, 7), (1.5, 6), 'R4 (RIGHT)', 'solid', '#2563EB'),
        ((1.5, 6), (0, 5), 'R2 (DOWN)', 'dashed', '#64748B'),
        ((1.5, 6), (3, 5), 'R4 (RIGHT)', 'solid', '#2563EB'),
        ((3, 5), (3, 4), 'R4 (RIGHT)', 'solid', '#2563EB'),
        ((3, 4), (3, 3), 'R4 (RIGHT)', 'solid', '#2563EB'),
        ((3, 3), (3, 2), 'R2 (DOWN)', 'solid', '#2563EB'),
        ((3, 2), (3, 1), 'R2 (DOWN)', 'solid', '#2563EB'),
        ((3, 1), (3, 0), 'R2 (DOWN)', 'solid', '#16A34A')
    ]
    
    for (x1, y1), (x2, y2), edge_label, style, col in edges:
        ax.plot([x1, x2], [y1, y2], ls=style, color=col, lw=2, zorder=1)
        mid_x, mid_y = (x1 + x2)/2, (y1 + y2)/2
        ax.text(mid_x + 0.35, mid_y, edge_label, fontsize=7.5, fontweight='bold', color=col, va='center')
        
    for lvl, x, y, title, sub, bg in tree_nodes:
        bbox = dict(boxstyle='round,pad=0.4', facecolor=bg, edgecolor='black', lw=1.2)
        ax.text(x, y, f"{title}\n{sub}", ha='center', va='center', color='white', fontsize=8, fontweight='bold', bbox=bbox, zorder=2)
        ax.text(-3, y, f"Kedalaman d = {7 - y}", fontsize=8, fontweight='bold', color='#64748B', va='center')
        
    ax.set_xlim(-4, 6)
    ax.set_ylim(-0.8, 7.8)
    ax.set_title('Gambar 3: Pohon Pelacakan (Search Tree) dari Keadaan Awal Menuju Tujuan T1(14,13)\nMenampilkan Penelusuran Greedy Best-First Search dengan Pemangkasan Cabang Tidak Optimal', fontsize=11, fontweight='bold', pad=15)
    ax.axis('off')
    plt.tight_layout()
    fig.savefig(os.path.join(ASSETS_DIR, 'fig3_search_tree.png'))
    plt.close()
    print("Fig 3 generated: fig3_search_tree.png")

# -------------------------------------------------------------
# Gambar 4: Trajectory Lintasan Langkah demi Langkah Studi Kasus 1
# -------------------------------------------------------------
def plot_figure_4():
    steps = sim_data['case_study_1']['steps']
    
    fig, ax = plt.subplots(figsize=(8, 8), dpi=300)
    ax.set_xlim(8.5, 15.5)
    ax.set_ylim(14.5, 8.5)
    
    for x in range(8, 17):
        ax.axvline(x - 0.5, color='#E2E8F0', lw=1.2)
    for y in range(8, 16):
        ax.axhline(y - 0.5, color='#E2E8F0', lw=1.2)
        
    ax.set_xticks(range(9, 16))
    ax.set_yticks(range(9, 15))
    ax.set_xlabel('Koordinat Kolom X', fontsize=10, fontweight='bold')
    ax.set_ylabel('Koordinat Baris Y', fontsize=10, fontweight='bold')
    ax.set_title('Gambar 4: Lintasan Gerak Ular Langkah demi Langkah (Studi Kasus 1)\nPerjalanan 7 Langkah Optimal dari S0(10,10) menuju T1(14,13)', fontsize=11, fontweight='bold', pad=15)
    
    ax.add_patch(patches.Rectangle((9.6, 8.6), 0.8, 0.8, facecolor='#EA580C', edgecolor='#9A3412', lw=1.5))
    ax.text(10, 9, 'Ekor t=0', color='white', fontsize=7, fontweight='bold', ha='center', va='center')
    
    colors = plt.cm.viridis(np.linspace(0.1, 0.9, len(steps) + 1))
    
    ax.add_patch(patches.Circle((10, 10), 0.35, facecolor=colors[0], edgecolor='black', lw=1.5, zorder=3))
    ax.text(10, 10, 'S0', color='white', fontsize=8, fontweight='bold', ha='center', va='center', zorder=4)
    
    prev_pos = (10, 10)
    for i, s in enumerate(steps):
        next_pos = tuple(s['next_head'])
        ax.annotate('', xy=next_pos, xytext=prev_pos,
                    arrowprops=dict(arrowstyle='->', color='#1E293B', lw=2, mutation_scale=12), zorder=2)
        
        fc = '#16A34A' if i == len(steps)-1 else colors[i+1]
        label = f"T1\nt={i+1}" if i == len(steps)-1 else f"t={i+1}"
        ax.add_patch(patches.Circle(next_pos, 0.35, facecolor=fc, edgecolor='black', lw=1.5, zorder=3))
        ax.text(next_pos[0], next_pos[1], label, color='white', fontsize=7.5, fontweight='bold', ha='center', va='center', zorder=4)
        prev_pos = next_pos
        
    ax.grid(False)
    plt.tight_layout()
    fig.savefig(os.path.join(ASSETS_DIR, 'fig4_trajectory_case1.png'))
    plt.close()
    print("Fig 4 generated: fig4_trajectory_case1.png")

# -------------------------------------------------------------
# Gambar 5: Penghindaran Rintangan Tubuh Sendiri (Studi Kasus 2)
# -------------------------------------------------------------
def plot_figure_5():
    fig, ax = plt.subplots(figsize=(8, 7), dpi=300)
    ax.set_xlim(11.5, 16.5)
    ax.set_ylim(14.5, 10.5)
    
    for x in range(11, 18):
        ax.axvline(x - 0.5, color='#E2E8F0', lw=1.2)
    for y in range(10, 16):
        ax.axhline(y - 0.5, color='#E2E8F0', lw=1.2)
        
    ax.set_xticks(range(12, 17))
    ax.set_yticks(range(11, 15))
    ax.set_xlabel('Koordinat Kolom X', fontsize=10, fontweight='bold')
    ax.set_ylabel('Koordinat Baris Y', fontsize=10, fontweight='bold')
    ax.set_title('Gambar 5: Penghindaran Rintangan Badan Sendiri (Studi Kasus 2)\nPenolakan Aturan R8 pada Sel (14,12) dan Eksekusi Lintasan Detour Aman', fontsize=11, fontweight='bold', pad=15)
    
    ax.add_patch(patches.Rectangle((12.6, 11.6), 0.8, 0.8, facecolor='#EA580C', edgecolor='#9A3412', lw=1.5, zorder=2))
    ax.text(13, 12, 'Badan\n(13,12)', color='white', fontsize=7.5, fontweight='bold', ha='center', va='center', zorder=3)
    
    ax.add_patch(patches.Rectangle((13.6, 11.6), 0.8, 0.8, facecolor='#DC2626', edgecolor='#7F1D1D', lw=2, zorder=2))
    ax.text(14, 12, 'Badan\n(14,12)', color='white', fontsize=7.5, fontweight='bold', ha='center', va='center', zorder=3)
    
    ax.add_patch(patches.Circle((14, 13), 0.38, facecolor='#2563EB', edgecolor='black', lw=2, zorder=4))
    ax.text(14, 13, 'Kepala\n(14,13)', color='white', fontsize=7.5, fontweight='bold', ha='center', va='center', zorder=5)
    
    ax.add_patch(patches.Circle((14, 11), 0.38, facecolor='#16A34A', edgecolor='#14532D', lw=2, zorder=4))
    ax.text(14, 11, 'Snack T2\n(14,11)', color='white', fontsize=7.5, fontweight='bold', ha='center', va='center', zorder=5)
    
    ax.annotate('', xy=(14, 12.2), xytext=(14, 12.8),
                arrowprops=dict(arrowstyle='->', color='red', lw=2.5, ls=':'), zorder=4)
    ax.text(14, 12.5, '✕ DITOLAK R8', color='#B91C1C', fontsize=8.5, fontweight='bold', ha='center', va='center',
            bbox=dict(boxstyle='round,pad=0.2', facecolor='#FEE2E2', edgecolor='#DC2626'))
    
    detour_path = [(14, 13), (15, 13), (15, 12), (14, 12), (14, 11)]
    for i in range(len(detour_path)-1):
        p1, p2 = detour_path[i], detour_path[i+1]
        ax.annotate('', xy=p2, xytext=p1,
                    arrowprops=dict(arrowstyle='->', color='#16A34A', lw=2.5), zorder=6)
        if i > 0 and i < len(detour_path)-1:
            ax.add_patch(patches.Circle(p2, 0.28, facecolor='#D97706', edgecolor='black', lw=1.2, zorder=7))
            ax.text(p2[0], p2[1], f"t={i}", color='white', fontsize=7.5, fontweight='bold', ha='center', va='center', zorder=8)
            
    ax.grid(False)
    plt.tight_layout()
    fig.savefig(os.path.join(ASSETS_DIR, 'fig5_self_avoidance_case2.png'))
    plt.close()
    print("Fig 5 generated: fig5_self_avoidance_case2.png")

# -------------------------------------------------------------
# Gambar 6: Grafik Komparasi Kinerja Algoritma (100 Runs)
# -------------------------------------------------------------
def plot_figure_6():
    bench = sim_data['benchmarks']
    algos = list(bench.keys())
    
    scores = [bench[a]['avg_score'] for a in algos]
    nodes = [bench[a]['avg_nodes_expanded'] for a in algos]
    times = [bench[a]['avg_time_ms'] for a in algos]
    survival = [bench[a]['survival_rate_pct'] for a in algos]
    
    fig, axes = plt.subplots(2, 2, figsize=(10, 8), dpi=300)
    fig.suptitle('Gambar 6: Perbandingan Kinerja Strategi Kontrol AI Snake Game (100 Episode)\nEvaluasi Greedy Best-First vs BFS vs A*', fontsize=13, fontweight='bold', color='#0F172A')
    
    colors = ['#2563EB', '#D97706', '#16A34A']
    x_pos = np.arange(len(algos))
    
    # 1. Skor Rata-rata
    axes[0, 0].bar(x_pos, scores, color=colors, edgecolor='black', width=0.55)
    axes[0, 0].set_title('(a) Rata-rata Skor / Makanan Dimakan', fontsize=10, fontweight='bold')
    axes[0, 0].set_ylabel('Skor Rata-rata', fontsize=9)
    for i, v in enumerate(scores):
        axes[0, 0].text(i, v + 0.8, f"{v}", ha='center', fontweight='bold', fontsize=9)
    axes[0, 0].set_ylim(0, max(scores) * 1.2)
    
    # 2. Node Diekspansi
    axes[0, 1].bar(x_pos, nodes, color=colors, edgecolor='black', width=0.55)
    axes[0, 1].set_title('(b) Rata-rata Node Diekspansi per Langkah', fontsize=10, fontweight='bold')
    axes[0, 1].set_ylabel('Banyak Simpul (Nodes)', fontsize=9)
    for i, v in enumerate(nodes):
        axes[0, 1].text(i, v + 2.5, f"{v}", ha='center', fontweight='bold', fontsize=9)
    axes[0, 1].set_ylim(0, max(nodes) * 1.2)
    
    # 3. Waktu Eksekusi (ms)
    axes[1, 0].bar(x_pos, times, color=colors, edgecolor='black', width=0.55)
    axes[1, 0].set_title('(c) Waktu Komputasi per Langkah (ms)', fontsize=10, fontweight='bold')
    axes[1, 0].set_ylabel('Milidetik (ms)', fontsize=9)
    for i, v in enumerate(times):
        axes[1, 0].text(i, v + 0.01, f"{v:.4f} ms", ha='center', fontweight='bold', fontsize=9)
    axes[1, 0].set_ylim(0, max(times) * 1.3)
    
    # 4. Survival Rate (%)
    axes[1, 1].bar(x_pos, survival, color=colors, edgecolor='black', width=0.55)
    axes[1, 1].set_title('(d) Tingkat Bertahan Hidup (Skor >= 10)', fontsize=10, fontweight='bold')
    axes[1, 1].set_ylabel('Persentase Sukses (%)', fontsize=9)
    for i, v in enumerate(survival):
        axes[1, 1].text(i, v + 2, f"{v}%", ha='center', fontweight='bold', fontsize=9)
    axes[1, 1].set_ylim(0, 115)
    
    for ax in axes.flat:
        ax.set_xticks(x_pos)
        ax.set_xticklabels(['Greedy BFS', 'BFS', 'A* Search'], fontsize=9, fontweight='bold')
        ax.grid(axis='y', linestyle='--', alpha=0.7)
        
    plt.tight_layout()
    fig.savefig(os.path.join(ASSETS_DIR, 'fig6_algorithm_performance.png'))
    plt.close()
    print("Fig 6 generated successfully: fig6_algorithm_performance.png")

if __name__ == '__main__':
    plot_figure_1()
    plot_figure_2()
    plot_figure_3()
    plot_figure_4()
    plot_figure_5()
    plot_figure_6()
    print("Semua visualisasi diagram grafis berhasil diperbarui!")
