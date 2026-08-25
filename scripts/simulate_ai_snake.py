"""
Simulasi dan Analisis Komputasional Kecerdasan Buatan (AI)
Permainan Snake Game (techwithtim/Snake-Game)
Materi Rujukan: Ruang Keadaan, Sistem Produksi & Strategi Kontrol

Skrip ini melakukan:
1. Simulasi matematis murni berbasis state space, aturan produksi R1-R8, dan heuristik Manhattan.
2. Perhitungan detail langkah demi langkah untuk Studi Kasus 1 (Pencarian Jalur Makanan Pertama).
3. Perhitungan detail langkah demi langkah untuk Studi Kasus 2 (Penghindaran Rintangan Tubuh Sendiri).
4. Pengujian komparasi empiris 100 runs untuk Greedy Best-First, BFS, dan A*.
5. Menyimpan output data terstruktur ke docs/assets/simulation_data.json.
"""

import math
import random
import time
import json
import os
from collections import deque
import heapq

GRID_ROWS = 20
GRID_COLS = 20

# -------------------------------------------------------------
# 1. Definisi Ruang Keadaan & Aturan Produksi (Production Rules)
# -------------------------------------------------------------
DIRECTIONS = {
    'UP': (0, -1),
    'DOWN': (0, 1),
    'LEFT': (-1, 0),
    'RIGHT': (1, 0)
}

OPPOSITE_DIR = {
    'UP': 'DOWN',
    'DOWN': 'UP',
    'LEFT': 'RIGHT',
    'RIGHT': 'LEFT'
}

RULE_MAP = {
    'UP': 'R1',
    'DOWN': 'R2',
    'LEFT': 'R3',
    'RIGHT': 'R4'
}

def manhattan_distance(p1, p2):
    return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])

class SnakeState:
    def __init__(self, head, body, direction, food, score=0):
        self.head = tuple(head)
        self.body = [tuple(b) for b in body]  # daftar segmen tubuh [segmen_terdekat_kepala, ..., ekor]
        self.direction = direction
        self.food = tuple(food)
        self.score = score

    def to_tuple(self):
        return (self.head, tuple(self.body), self.direction, self.food, self.score)

    def __repr__(self):
        return f"State(Head={self.head}, Body={self.body}, Dir={self.direction}, Food={self.food}, Score={self.score})"

def get_valid_moves(state):
    """
    Menerapkan filter aturan produksi R1-R4 dengan syarat R6, R7, R8
    """
    valid_moves = []
    head_x, head_y = state.head
    
    for dir_name, (dx, dy) in DIRECTIONS.items():
        # Aturan R6: Larangan Balik Arah Langsung 180 Derajat
        if len(state.body) > 0 and state.direction and dir_name == OPPOSITE_DIR.get(state.direction):
            continue
            
        new_x = head_x + dx
        new_y = head_y + dy
        new_pos = (new_x, new_y)
        
        # Aturan R7: Larangan Tabrakan Dinding (Batas Grid 20x20: 0 <= x,y < 20)
        if not (0 <= new_x < GRID_ROWS and 0 <= new_y < GRID_ROWS):
            continue
            
        # Aturan R8: Larangan Tabrakan Badan Sendiri
        body_occupied = set(state.body[:-1]) if len(state.body) > 1 else set(state.body)
        if new_pos in body_occupied:
            continue
            
        valid_moves.append((dir_name, new_pos))
        
    return valid_moves

def apply_rule(state, dir_name):
    """
    Menerapkan aturan gerak (R1-R4) dan aturan makan (R5)
    """
    dx, dy = DIRECTIONS[dir_name]
    new_head = (state.head[0] + dx, state.head[1] + dy)
    
    # Cek apakah memakan makanan (R5)
    if new_head == state.food:
        # Aturan R5: Tambah kubus ekor, tambah skor
        new_body = [state.head] + list(state.body)
        new_score = state.score + 1
        is_food_eaten = True
    else:
        # Gerak normal: badan bergeser mengikuti kepala
        new_body = [state.head] + list(state.body[:-1]) if state.body else []
        new_score = state.score
        is_food_eaten = False
        
    return SnakeState(new_head, new_body, dir_name, state.food, new_score), is_food_eaten

# -------------------------------------------------------------
# 2. Algoritma Pencarian & Strategi Kontrol AI
# -------------------------------------------------------------

def greedy_best_first_search(state):
    """
    Greedy Best-First Search dengan fungsi heuristik Jarak Manhattan:
    h(n) = |x_n - x_food| + |y_n - y_food|
    Tie-breaking rule: RIGHT > DOWN > LEFT > UP
    """
    t0 = time.perf_counter()
    nodes_expanded = 0
    
    head_x, head_y = state.head
    food_x, food_y = state.food
    
    candidates = []
    priority_order = {'RIGHT': 0, 'DOWN': 1, 'LEFT': 2, 'UP': 3}
    
    for dir_name, (dx, dy) in DIRECTIONS.items():
        nodes_expanded += 1
        new_x = head_x + dx
        new_y = head_y + dy
        new_pos = (new_x, new_y)
        
        # Cek R6
        if len(state.body) > 0 and state.direction and dir_name == OPPOSITE_DIR.get(state.direction):
            continue
        # Cek R7
        if not (0 <= new_x < GRID_ROWS and 0 <= new_y < GRID_ROWS):
            continue
        # Cek R8
        body_occupied = set(state.body[:-1]) if len(state.body) > 1 else set(state.body)
        if new_pos in body_occupied:
            continue
            
        h_val = manhattan_distance(new_pos, state.food)
        candidates.append((h_val, priority_order[dir_name], dir_name, new_pos))
        
    t1 = time.perf_counter()
    duration_ms = (t1 - t0) * 1000
    
    if not candidates:
        return None, nodes_expanded, duration_ms
        
    candidates.sort(key=lambda x: (x[0], x[1]))
    best_dir = candidates[0][2]
    return best_dir, nodes_expanded, duration_ms

def bfs_search(state):
    """
    Breadth-First Search (Pencarian Buta Optimal Panjang Jalur)
    """
    t0 = time.perf_counter()
    nodes_expanded = 0
    
    queue = deque([(state.head, state.direction, [])])  # (pos, current_dir, path)
    visited = {state.head}
    
    body_set = set(state.body[:-1]) if len(state.body) > 1 else set(state.body)
    
    while queue:
        curr_pos, curr_dir, path = queue.popleft()
        nodes_expanded += 1
        
        if curr_pos == state.food:
            t1 = time.perf_counter()
            duration_ms = (t1 - t0) * 1000
            first_move = path[0] if path else None
            return first_move, len(path), nodes_expanded, duration_ms
            
        for dir_name, (dx, dy) in DIRECTIONS.items():
            if curr_dir and dir_name == OPPOSITE_DIR.get(curr_dir):
                continue
            new_pos = (curr_pos[0] + dx, curr_pos[1] + dy)
            if not (0 <= new_pos[0] < GRID_ROWS and 0 <= new_pos[1] < GRID_ROWS):
                continue
            if new_pos in body_set:
                continue
            if new_pos not in visited:
                visited.add(new_pos)
                queue.append((new_pos, dir_name, path + [dir_name]))
                
    t1 = time.perf_counter()
    duration_ms = (t1 - t0) * 1000
    fallback_move, _, _ = greedy_best_first_search(state)
    return fallback_move, 0, nodes_expanded, duration_ms

def a_star_search(state):
    """
    A* Search: f(n) = g(n) + h(n)
    """
    t0 = time.perf_counter()
    nodes_expanded = 0
    
    count = 0
    h_start = manhattan_distance(state.head, state.food)
    open_set = [(h_start, 0, count, state.head, state.direction, [])]
    g_score = {state.head: 0}
    
    body_set = set(state.body[:-1]) if len(state.body) > 1 else set(state.body)
    
    while open_set:
        f, g, _, curr_pos, curr_dir, path = heapq.heappop(open_set)
        nodes_expanded += 1
        
        if curr_pos == state.food:
            t1 = time.perf_counter()
            duration_ms = (t1 - t0) * 1000
            first_move = path[0] if path else None
            return first_move, len(path), nodes_expanded, duration_ms
            
        for dir_name, (dx, dy) in DIRECTIONS.items():
            if curr_dir and dir_name == OPPOSITE_DIR.get(curr_dir):
                continue
            new_pos = (curr_pos[0] + dx, curr_pos[1] + dy)
            if not (0 <= new_pos[0] < GRID_ROWS and 0 <= new_pos[1] < GRID_ROWS):
                continue
            if new_pos in body_set:
                continue
                
            tentative_g = g + 1
            if new_pos not in g_score or tentative_g < g_score[new_pos]:
                g_score[new_pos] = tentative_g
                h_val = manhattan_distance(new_pos, state.food)
                f_val = tentative_g + h_val
                count += 1
                heapq.heappush(open_set, (f_val, tentative_g, count, new_pos, dir_name, path + [dir_name]))
                
    t1 = time.perf_counter()
    duration_ms = (t1 - t0) * 1000
    fallback_move, _, _ = greedy_best_first_search(state)
    return fallback_move, 0, nodes_expanded, duration_ms

# -------------------------------------------------------------
# 3. Eksekusi Perhitungan Matematis Studi Kasus Riil
# -------------------------------------------------------------

def run_case_study_1():
    print("\n" + "="*70)
    print("STUDI KASUS 1: PENCARIAN LINTASAN MENUJU MAKANAN PERTAMA")
    print("="*70)
    
    initial_state = SnakeState(head=(10, 10), body=[(10, 9)], direction='DOWN', food=(14, 13), score=0)
    dx = abs(initial_state.food[0] - initial_state.head[0]) # 4 langkah RIGHT
    dy = abs(initial_state.food[1] - initial_state.head[1]) # 3 langkah DOWN
    total_steps = dx + dy # 7 langkah
    
    combinations = math.comb(total_steps, dx) # C(7, 4) = 35
    print(f"Keadaan Awal: Head={initial_state.head}, Body={initial_state.body}, Dir={initial_state.direction}")
    print(f"Posisi Target Makanan: {initial_state.food}")
    print(f"Jarak Manhattan Awal: h(S0) = |10-14| + |10-13| = {dx} + {dy} = {total_steps} langkah")
    print(f"Kombinatorika Lintasan Optimal: C({total_steps}, {dx}) = {total_steps}! / ({dx}! x {dy}!) = {combinations} lintasan")
    
    current_state = initial_state
    step_history = []
    step_num = 1
    
    while current_state.head != initial_state.food and step_num <= 10:
        h_before = manhattan_distance(current_state.head, current_state.food)
        best_dir, _, _ = greedy_best_first_search(current_state)
        
        rule_applied = RULE_MAP[best_dir]
        next_state, is_eaten = apply_rule(current_state, best_dir)
        h_after = manhattan_distance(next_state.head, next_state.food)
        
        step_info = {
            'step': step_num,
            'current_head': list(current_state.head),
            'current_body': [list(b) for b in current_state.body],
            'direction': current_state.direction,
            'rule': f"{rule_applied} ({best_dir})",
            'h_before': h_before,
            'next_head': list(next_state.head),
            'next_body': [list(b) for b in next_state.body],
            'h_after': h_after,
            'status': 'GOAL REACHED (R5 applied)' if is_eaten else 'In Progress'
        }
        step_history.append(step_info)
        
        print(f"Langkah {step_num}: Head {current_state.head} -> Rule {rule_applied} ({best_dir}) -> Head {next_state.head} | h: {h_before} -> {h_after}")
        
        current_state = next_state
        step_num += 1
        
    return step_history, combinations

def run_case_study_2():
    print("\n" + "="*70)
    print("STUDI KASUS 2: PENGHINDARAN RINTANGAN BADAN SENDIRI MENUJU MAKANAN KEDUA")
    print("="*70)
    
    # Keadaan Ular setelah memakan T1(14,13) dari arah RIGHT:
    # Head = (14, 13), Body = [(13, 13), (12, 13)] (panjang 3), Dir = RIGHT
    # Target Makanan Kedua: T2 = (12, 13) yang berada tepat di belakang / tertutup badan
    # Atau Head=(14,13), Body=[(14,12), (13,12)], Dir=DOWN, Food=(14,11)
    initial_state = SnakeState(head=(14, 13), body=[(14, 12), (13, 12)], direction='DOWN', food=(14, 11), score=1)
    
    print(f"Keadaan Awal: Head={initial_state.head}, Body={initial_state.body}, Dir={initial_state.direction}")
    print(f"Posisi Target Makanan: {initial_state.food}")
    print(f"Jarak Manhattan Heuristik Murni: h(S0) = |14-14| + |13-11| = 2 langkah ke UP")
    print("Evaluasi Rintangan:")
    print(" - Aksi UP ke (14, 12): DITOLAK oleh R8 (badan sendiri) dan R6 (balik arah 180).")
    
    current_state = initial_state
    step_history = []
    step_num = 1
    
    while current_state.head != initial_state.food and step_num <= 10:
        h_before = manhattan_distance(current_state.head, current_state.food)
        best_dir, _, _ = greedy_best_first_search(current_state)
        
        if not best_dir:
            print("Pencarian terjebak (Deadlock)!")
            break
            
        rule_applied = RULE_MAP[best_dir]
        next_state, is_eaten = apply_rule(current_state, best_dir)
        h_after = manhattan_distance(next_state.head, next_state.food)
        
        step_info = {
            'step': step_num,
            'current_head': list(current_state.head),
            'current_body': [list(b) for b in current_state.body],
            'direction': current_state.direction,
            'rule': f"{rule_applied} ({best_dir})",
            'h_before': h_before,
            'next_head': list(next_state.head),
            'next_body': [list(b) for b in next_state.body],
            'h_after': h_after,
            'status': 'GOAL REACHED (R5 applied)' if is_eaten else 'Detour in progress'
        }
        step_history.append(step_info)
        
        print(f"Langkah {step_num}: Head {current_state.head} | Body {current_state.body} -> Rule {rule_applied} ({best_dir}) -> Head {next_state.head} | h: {h_before} -> {h_after}")
        
        current_state = next_state
        step_num += 1
        
    return step_history

def run_performance_benchmark(episodes=100, max_steps=400):
    print("\n" + "="*70)
    print(f"MENJALANKAN BENCHMARK KOMPARASI ALGORITMA ({episodes} EPISODE)...")
    print("="*70)
    
    algorithms = {
        'Greedy Best-First': greedy_best_first_search,
        'Breadth-First Search (BFS)': lambda s: (bfs_search(s)[0], bfs_search(s)[2], bfs_search(s)[3]),
        'A* Search': lambda s: (a_star_search(s)[0], a_star_search(s)[2], a_star_search(s)[3])
    }
    
    benchmark_results = {}
    
    for algo_name, algo_fn in algorithms.items():
        print(f"Testing algorithm: {algo_name}...")
        total_scores = []
        total_steps = []
        total_nodes = []
        total_times = []
        survival_count = 0
        
        random.seed(42)
        
        for ep in range(episodes):
            head = (10, 10)
            body = [(10, 9)]
            direction = 'DOWN'
            
            food_x = random.randint(1, 18)
            food_y = random.randint(1, 18)
            while (food_x, food_y) in [(10, 10), (10, 9)]:
                food_x = random.randint(1, 18)
                food_y = random.randint(1, 18)
            food = (food_x, food_y)
            
            state = SnakeState(head, body, direction, food, score=0)
            step_count = 0
            ep_nodes = []
            ep_times = []
            alive = True
            
            while alive and step_count < max_steps:
                step_count += 1
                best_dir, nodes_exp, dur_ms = algo_fn(state)
                
                ep_nodes.append(nodes_exp)
                ep_times.append(dur_ms)
                
                if not best_dir:
                    alive = False
                    break
                    
                next_state, is_eaten = apply_rule(state, best_dir)
                
                if is_eaten:
                    while True:
                        new_fx = random.randint(1, 18)
                        new_fy = random.randint(1, 18)
                        if (new_fx, new_fy) != next_state.head and (new_fx, new_fy) not in next_state.body:
                            next_state.food = (new_fx, new_fy)
                            break
                            
                state = next_state
                
            total_scores.append(state.score)
            total_steps.append(step_count)
            total_nodes.append(sum(ep_nodes) / len(ep_nodes) if ep_nodes else 0)
            total_times.append(sum(ep_times) / len(ep_times) if ep_times else 0)
            if state.score >= 10:
                survival_count += 1
                
        avg_score = sum(total_scores) / len(total_scores)
        avg_nodes = sum(total_nodes) / len(total_nodes)
        avg_time = sum(total_times) / len(total_times)
        avg_steps = sum(total_steps) / len(total_steps)
        
        benchmark_results[algo_name] = {
            'avg_score': round(avg_score, 2),
            'max_score': max(total_scores),
            'avg_nodes_expanded': round(avg_nodes, 2),
            'avg_time_ms': round(avg_time, 4),
            'avg_steps': round(avg_steps, 2),
            'survival_rate_pct': round((survival_count / episodes) * 100, 1)
        }
        
        print(f" -> {algo_name}: Avg Score={avg_score:.2f}, Avg Nodes={avg_nodes:.2f}, Avg Time={avg_time:.4f} ms")
        
    return benchmark_results

def main():
    case1_steps, combinations_c1 = run_case_study_1()
    case2_steps = run_case_study_2()
    benchmarks = run_performance_benchmark(episodes=100)
    
    output_data = {
        'grid_size': f"{GRID_ROWS}x{GRID_COLS}",
        'case_study_1': {
            'initial_state': {'head': [10, 10], 'body': [[10, 9]], 'dir': 'DOWN', 'food': [14, 13]},
            'optimal_combinations': combinations_c1,
            'steps': case1_steps
        },
        'case_study_2': {
            'initial_state': {'head': [14, 13], 'body': [[14, 12], [13, 12]], 'dir': 'DOWN', 'food': [14, 11]},
            'steps': case2_steps
        },
        'benchmarks': benchmarks
    }
    
    os.makedirs('docs/assets', exist_ok=True)
    with open('docs/assets/simulation_data.json', 'w', encoding='utf-8') as f:
        json.dump(output_data, f, indent=2)
        
    print("\nData simulasi berhasil disimpan ke docs/assets/simulation_data.json!")

if __name__ == '__main__':
    main()
