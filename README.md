# 🐍 Snake Game & Autonomous AI Search Agent
### *Representasi Ruang Keadaan, Sistem Produksi, dan Evaluasi Strategi Kontrol AI*

[![Python](https://img.shields.io/badge/Python-3.8%2B%20%7C%203.14-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Pygame-CE](https://img.shields.io/badge/Engine-Pygame--CE%202.5%2B-orange?logo=python&logoColor=white)](https://pyga.me/)
[![AI-Search](https://img.shields.io/badge/AI%20Algorithms-Greedy%20BFS%20%7C%20A*%20%7C%20BFS-green)](https://github.com/)
[![Base Repo](https://img.shields.io/badge/Base%20Repo-techwithtim%2FSnake--Game-blueviolet?logo=github)](https://github.com/techwithtim/Snake-Game)
[![Status](https://img.shields.io/badge/Status-Completed-success)](#)

<div align="center">
  <img src="docs/assets/preview.png" alt="Snake Game Gameplay & AI Preview" width="200"/>
</div>

---

## 📌 Daftar Isi
- [Tentang Proyek](#-tentang-proyek)
- [Fitur Utama](#-fitur-utama)
- [Preview Visualisasi](#-preview-visualisasi)
- [Hasil Uji & Evaluasi Performansi](#-hasil-uji--evaluasi-performansi)
- [Formulasi Teori Kecerdasan Buatan](#-formulasi-teori-kecerdasan-buatan)
  - [1. Representasi Ruang Keadaan](#1-representasi-ruang-keadaan-state-space)
  - [2. Himpunan Aturan Produksi](#2-himpunan-aturan-produksi-r1---r8)
- [Panduan Instalasi & Menjalankan Program](#-panduan-instalasi--menjalankan-program)
  - [1. Prasyarat & Instalasi Lingkungan](#1-prasyarat--instalasi-lingkungan)
  - [2. Menjalankan Game Manual](#2-menjalankan-game-manual-player-mode)
  - [3. Menjalankan Game dengan AI Autopilot](#3-menjalankan-game-dengan-ai-autopilot-live-gui)
  - [4. Menjalankan Simulasi Komputasional & Benchmark](#4-menjalankan-simulasi-komputasional--benchmark)
  - [5. Menghasilkan Diagram Grafis Visualisasi (300 DPI)](#5-menghasilkan-diagram-grafis-visualisasi-300-dpi)
  - [6. Mengompilasi Laporan Word (.docx)](#6-mengompilasi-laporan-word-docx)
- [Struktur Direktori Proyek](#-struktur-direktori-proyek)
- [Kontrol Keyboard](#-kontrol-keyboard)
- [Referensi & Daftar Pustaka](#-referensi--daftar-pustaka)

---

## 📖 Tentang Proyek
Repositori ini dikembangkan berdasarkan basis proyek permainan ular klasik [**techwithtim/Snake-Game**](https://github.com/techwithtim/Snake-Game) oleh Tech With Tim. Proyek ini diperluas dan dianalisis secara komprehensif untuk memenuhi tugas mata kuliah **Kecerdasan Buatan (Artificial Intelligence)**.

Pembaruan utama yang ditambahkan mencakup:
1. **Formulasi Ruang Keadaan (*State Space*)**: Memodelkan dinamika pergerakan dan pertumbuhan ular ke dalam formulasi formal 5-tuple $S = (\text{Kepala}, \text{Badan}, \text{Arah}, \text{Makanan}, \text{Skor})$ pada grid $20 \times 20$.
2. **Sistem Produksi ($R_1 - R_8$)**: Mendefinisikan himpunan aturan produksi lengkap untuk navigasi, pertumbuhan saat makan, serta aturan pembatas integritas (pencegahan tabrakan dinding dan badan sendiri).
3. **Agen Pencarian AI Otonom**: Mengembangkan agen pencarian heuristik (*Greedy Best-First Search*, *Breadth-First Search*, dan *A\* Search*) yang dapat memainkan permainan secara otomatis (*live autopilot*) maupun diuji melalui simulasi komputasional.
4. **Generator Visualisasi & Laporan Akademik**: Skrip otomatis untuk menghasilkan diagram publikasi (300 DPI) dan dokumen laporan Microsoft Word (`.docx`).

Seluruh data, tabel transisi langkah-demi-langkah, graf keadaan, dan pohon pelacakan dihitung secara presisi langsung dari parameter riil permainan pada grid $20 \times 20$.

---

## ✨ Fitur Utama
1. **🎮 Game Playable & Halus**:
   - Kompatibel penuh dengan Python 3.8 hingga Python 3.14 via `pygame-ce`.
   - Kontrol responsif menggunakan *Arrow Keys* atau tombol *WASD*.
   - Fitur **Pause / Resume** (<kbd>P</kbd> / <kbd>Space</kbd>) dengan overlay layar gelap.
   - Fitur **Instant Quit** (<kbd>Q</kbd> / <kbd>ESC</kbd>) yang menutup game secara bersih.
   - HUD skor dan sistem pencegahan *accidental self-reverse* 180°.
2. **🤖 Agen AI Otonom (Live GUI & Simulation)**:
   - Mode *Autopilot* cerdas berbasis *Greedy Best-First Search* dengan heuristik jarak Manhattan.
   - Algoritma penghindaran rintangan tabrakan dinding ($R_7$) dan badan sendiri ($R_8$).
   - Kemampuan beralih mode secara instan antara AI dan Manual (<kbd>M</kbd>).
3. **📊 Generator Analisis & Laporan Akademik**:
   - Skrip simulasi otomatis menghitung kombinatorika jalur optimal ($\binom{7}{4}=35$) dan tabel transisi.
   - Generator diagram publikasi beresolusi tinggi (300 DPI) menggunakan `matplotlib` dan `networkx`.
   - Generator dokumen laporan resmi Microsoft Word (`.docx`) terformat rapi sesuai silabus AI.

---

## 🖼️ Preview Visualisasi

### 1. Peta Ruang Keadaan Grid $20 \times 20$ (Keadaan Awal $S_0$)
Menampilkan posisi awal kepala ular $(10,10)$, segmen ekor $(10,9)$, target makanan $T_1(14,13)$, dan lintasan optimal 7 langkah.

<p align="center">
  <img src="docs/assets/fig1_grid_state.png" alt="Peta Ruang Keadaan Grid" width="480"/>
</p>

---

### 2. Graf Ruang Keadaan Level-1 & Evaluasi Heuristik
Menampilkan pembangkitan 4 simpul aksi dari $S_0$, nilai heuristik $h(n)$, serta penolakan aturan $R_6$ (larangan balik 180°).

<p align="center">
  <img src="docs/assets/fig2_state_graph_level1.png" alt="Graf Ruang Keadaan Level-1" width="520"/>
</p>

---

### 3. Pohon Pelacakan (Search Tree) & Pemangkasan Cabang
Menelusuri proses eksplorasi terarah dari simpul akar hingga simpul daun tujuan $T_1(14,13)$.

<p align="center">
  <img src="docs/assets/fig3_search_tree.png" alt="Pohon Pelacakan" width="500"/>
</p>

---

### 4. Penghindaran Rintangan Badan Sendiri (Studi Kasus 2)
Memvisualisasikan penolakan aturan $R_8$ pada sel $(14,12)$ dan eksekusi rute *detour* aman mengitari badan.

<p align="center">
  <img src="docs/assets/fig5_self_avoidance_case2.png" alt="Penghindaran Rintangan Badan" width="460"/>
</p>

---

## 📈 Hasil Uji & Evaluasi Performansi

Pengujian komparasi empiris dilakukan sebanyak **100 episode** permainan pada papan grid $20 \times 20$ riil:

<p align="center">
  <img src="docs/assets/fig6_algorithm_performance.png" alt="Grafik Komparasi Performansi AI" width="540"/>
</p>

### 📊 Tabel Hasil Uji Komparasi (100 Episode Eksperimen)

| Metode Pencarian | Tipe Algoritma | Rata-rata Skor | Node Diekspansi / Step | Waktu Komputasi / Step | Survival Rate (Skor $\ge 10$) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| 🚀 **Greedy Best-First** | Heuristik (*Informed*) | **26.59** | **4.00 simpul** | **0.0116 ms** | **94.0%** |
| 🔍 **Breadth-First Search (BFS)** | Pencarian Buta (*Blind*) | **31.40** | 107.30 simpul | 0.3026 ms | **98.0%** |
| 🌟 **A\* Search ($f = g + h$)** | Heuristik Optimal | **31.31** | 23.91 simpul | 0.1110 ms | **98.0%** |

#### 💡 Ringkasan Analisis Performansi:
- **Kompleksitas Waktu**: *Greedy Best-First Search* mengeksekusi langkah dalam **0.0116 ms** (26× lebih cepat dibanding BFS), menjamin kelancaran rendering game tanpa *frame drop*.
- **Kompleksitas Ruang**: *Greedy Best-First Search* hanya membutuhkan memori $O(1)$ tanpa antrian pohon pencarian besar.
- **Keoptimalan**: *A\* Search* memberikan keseimbangan terbaik antara efisiensi node diekspansi (hanya 23.91 node) dan skor optimal (31.31).

---

## 🧠 Formulasi Teori Kecerdasan Buatan

### 1. Representasi Ruang Keadaan (*State Space*)
Keadaan permainan direpresentasikan sebagai 5-tuple formal:
$$S = (\text{Kepala}, \text{Badan}, \text{Arah}, \text{Makanan}, \text{Skor})$$
- $\text{Kepala} = (x, y) \in [0, 19] \times [0, 19]$
- $\text{Badan} = [(x_1, y_1), (x_2, y_2), \dots, (x_k, y_k)]$
- $\text{Arah} \in \{\text{UP}, \text{DOWN}, \text{LEFT}, \text{RIGHT}\}$
- $\text{Makanan} = (x_f, y_f) \in [1, 18] \times [1, 18]$
- $\text{Skor} = k - 1$

### 2. Himpunan Aturan Produksi ($R_1 - R_8$)

| Kode | Kondisi (Sisi Kiri) | Aksi (Sisi Kanan) | Keterangan |
| :---: | :--- | :--- | :--- |
| **$R_1$** | $(x, y), y > 0 \land \text{Arah} \neq \text{DOWN}$ | $\to (x, y - 1), \text{Arah} = \text{UP}$ | Gerak Maju ke **ATAS (UP)** |
| **$R_2$** | $(x, y), y < 19 \land \text{Arah} \neq \text{UP}$ | $\to (x, y + 1), \text{Arah} = \text{DOWN}$ | Gerak Maju ke **BAWAH (DOWN)** |
| **$R_3$** | $(x, y), x > 0 \land \text{Arah} \neq \text{RIGHT}$ | $\to (x - 1, y), \text{Arah} = \text{LEFT}$ | Gerak Maju ke **KIRI (LEFT)** |
| **$R_4$** | $(x, y), x < 19 \land \text{Arah} \neq \text{LEFT}$ | $\to (x + 1, y), \text{Arah} = \text{RIGHT}$ | Gerak Maju ke **KANAN (RIGHT)** |
| **$R_5$** | $\text{Kepala}_{baru} = \text{Makanan}$ | $\text{Badan} \mathrel{+}= [\text{Ekor}_{lama}], \text{Skor} \mathrel{+}= 1, \text{Makanan} \to \text{Baru}$ | Aturan **MAKAN / Tumbuh (GROWTH)** |
| **$R_6$** | $\text{Arah}_{baru} = \text{Kebalikan 180° dari Arah}$ | Aksi **DITOLAK** (*Invalid Transition*) | Larangan Balik Arah Langsung |
| **$R_7$** | $x_{baru} < 0 \lor x_{baru} \ge 20 \lor y_{baru} < 0 \lor y_{baru} \ge 20$ | Status $\to$ **GAME OVER / Reset** | Larangan Tabrakan Dinding |
| **$R_8$** | $\text{Kepala}_{baru} \in \text{Himpunan Sel Badan}$ | Status $\to$ **GAME OVER / Reset** | Larangan Tabrakan Badan Sendiri |

---

## 🚀 Panduan Instalasi & Menjalankan Program

### 1. Prasyarat & Instalasi Lingkungan
Pastikan Anda telah memasang **Python 3.8+** pada sistem Anda:

```bash
# 1. Clone repositori
git clone https://github.com/Raka-coder/snake-game-state-analysis
cd snake-game-state-analysis

# 2. Buat virtual environment
python3 -m venv venv

# 3. Aktifkan virtual environment
# Linux/macOS:
source venv/bin/activate
# Windows:
# venv\Scripts\activate

# 4. Install dependensi
pip install -r requirements.txt
pip install matplotlib python-docx networkx
```

---

### 2. Menjalankan Game Manual (*Player Mode*)
Mainkan game Snake klasik dengan keyboard:

```bash
python snake.py
# atau
venv/bin/python snake.py
```

---

### 3. Menjalankan Game dengan AI Autopilot (*Live GUI*)
Tonton agen cerdas AI memainkan game secara otomatis di layar jendela Pygame:

```bash
venv/bin/python scripts/run_ai_game.py
```
> **Tip:** Tekan tombol <kbd>M</kbd> saat game berjalan untuk mengambil alih kendali (Manual) atau menyerahkan kembali ke AI.

---

### 4. Menjalankan Simulasi Komputasional & Benchmark
Menghitung langkah matematis Studi Kasus 1 & 2 serta menjalankan benchmark 100 episode:

```bash
venv/bin/python scripts/simulate_ai_snake.py
```
> **Output:** Data hasil simulasi tersimpan di `docs/assets/simulation_data.json`.

---

### 5. Menghasilkan Diagram Grafis Visualisasi (300 DPI)
Membuat ulang seluruh file gambar grafik dan pohon pencarian di `docs/assets/`:

```bash
venv/bin/python scripts/generate_visualizations.py
```

---

### 6. Mengompilasi Laporan Word (.docx)
Menghasilkan berkas dokumen laporan akademik Microsoft Word resmi lengkap:

```bash
venv/bin/python scripts/generate_docx_report.py
```
> **Output:** Berkas tersimpan di `docs/Laporan_Tugas_AI_Snake_Game.docx`.

---

## 📂 Struktur Direktori Proyek

```
Snake-Game/
├── docs/
│   ├── assets/                          # Aset gambar diagram visualisasi 300 DPI & dataset
│   │   ├── fig1_grid_state.png          # Peta Ruang Keadaan Grid 20x20
│   │   ├── fig2_state_graph_level1.png  # Graf Ruang Keadaan Level-1
│   │   ├── fig3_search_tree.png         # Pohon Pelacakan (Search Tree)
│   │   ├── fig4_trajectory_case1.png    # Lintasan Gerak Langkah demi Langkah
│   │   ├── fig5_self_avoidance_case2.png# Penghindaran Rintangan Tubuh Sendiri
│   │   ├── fig6_algorithm_performance.png# Grafik Komparasi Kinerja Algoritma
│   │   └── simulation_data.json         # Data numerik kalkulasi & benchmark
│   ├── LAPORAN_ANALISIS_AI_SNAKE_GAME.md# Laporan Analisis Lengkap Versi Markdown
│   └── Laporan_Tugas_AI_Snake_Game.docx # Laporan Dokumen Word Resmi
├── scripts/
│   ├── generate_docx_report.py          # Generator Dokumen Word (.docx)
│   ├── generate_visualizations.py       # Generator Gambar Diagram Visualisasi (Matplotlib)
│   ├── run_ai_game.py                   # Game Interaktif AI Autopilot (Pygame GUI)
│   └── simulate_ai_snake.py             # Engine Simulasi & Benchmark Algoritma AI
├── .gitignore                           # Git ignore konfigurasi
├── README.md                            # Dokumentasi utama proyek
├── requirements.txt                     # Dependensi Python paket (pygame-ce)
└── snake.py                             # Kode utama permainan Snake Game
```

---

## 🎮 Kontrol Keyboard

| Tombol | Aksi | Keterangan |
| :--- | :--- | :--- |
| <kbd>↑</kbd> <kbd>↓</kbd> <kbd>←</kbd> <kbd>→</kbd> / <kbd>W</kbd> <kbd>A</kbd> <kbd>S</kbd> <kbd>D</kbd> | Navigasi Arah | Mengubah arah gerak ular |
| <kbd>P</kbd> atau <kbd>Space</kbd> | Pause / Resume | Menghentikan sementara game |
| <kbd>M</kbd> *(pada run_ai_game.py)* | Toggle Mode | Beralih antara mode AI Autopilot dan Manual |
| <kbd>Q</kbd> atau <kbd>ESC</kbd> | Quit Game | Keluar dan menutup game secara bersih |

---

## 📚 Referensi & Daftar Pustaka
Base Game Repository: [techwithtim/Snake-Game](https://github.com/techwithtim/Snake-Game) oleh Tech With Tim.

---
