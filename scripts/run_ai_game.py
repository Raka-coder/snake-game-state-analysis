"""
Interactive AI Snake Game Player (Live Visualization)
Menjalankan permainan Snake Game dengan Agen Otonom AI (Greedy Best-First Search / A*)
yang dapat ditonton secara langsung di layar.
Tombol:
- P / Space : Pause / Resume
- M : Ganti Mode (AI Otonom <-> Manual Keyboard)
- Q / ESC : Keluar
"""

import math
import random
import sys
import pygame

width = 500
height = 500
rows = 20
SPEED = 8  # Kecepatan visualisasi AI

DIRECTIONS = {
    'UP': (0, -1),
    'DOWN': (0, 1),
    'LEFT': (-1, 0),
    'RIGHT': (1, 0)
}

OPPOSITE = {
    'UP': 'DOWN',
    'DOWN': 'UP',
    'LEFT': 'RIGHT',
    'RIGHT': 'LEFT'
}

class cube:
    def __init__(self, start, dirnx=1, dirny=0, color=(255, 0, 0)):
        self.pos = start
        self.dirnx = dirnx
        self.dirny = dirny
        self.color = color

    def move(self, dirnx, dirny):
        self.dirnx = dirnx
        self.dirny = dirny
        self.pos = (self.pos[0] + self.dirnx, self.pos[1] + self.dirny)

    def draw(self, surface, eyes=False):
        dis = width // rows
        i, j = self.pos
        pygame.draw.rect(surface, self.color, (i * dis + 1, j * dis + 1, dis - 2, dis - 2))
        if eyes:
            centre = dis // 2
            radius = 3
            pygame.draw.circle(surface, (0, 0, 0), (i * dis + centre - radius, j * dis + 8), radius)
            pygame.draw.circle(surface, (0, 0, 0), (i * dis + dis - radius * 2, j * dis + 8), radius)

class snake:
    def __init__(self, color, pos):
        self.color = color
        self.head = cube(pos)
        self.body = [self.head]
        self.turns = {}
        self.dirnx = 0
        self.dirny = 1

    def get_dir_name(self):
        for name, (dx, dy) in DIRECTIONS.items():
            if self.dirnx == dx and self.dirny == dy:
                return name
        return 'DOWN'

    def change_dir(self, dirnx, dirny):
        if len(self.body) > 1 and (dirnx == -self.dirnx and dirny == -self.dirny):
            return
        self.dirnx = dirnx
        self.dirny = dirny
        self.turns[self.head.pos[:]] = [self.dirnx, self.dirny]

    def move(self):
        for i, c in enumerate(self.body):
            p = c.pos[:]
            if p in self.turns:
                turn = self.turns[p]
                c.move(turn[0], turn[1])
                if i == len(self.body) - 1:
                    self.turns.pop(p)
            else:
                c.move(c.dirnx, c.dirny)

    def reset(self, pos):
        self.head = cube(pos)
        self.body = [self.head]
        self.turns = {}
        self.dirnx = 0
        self.dirny = 1

    def addCube(self):
        tail = self.body[-1]
        dx, dy = tail.dirnx, tail.dirny
        if dx == 1 and dy == 0:
            self.body.append(cube((tail.pos[0] - 1, tail.pos[1])))
        elif dx == -1 and dy == 0:
            self.body.append(cube((tail.pos[0] + 1, tail.pos[1])))
        elif dx == 0 and dy == 1:
            self.body.append(cube((tail.pos[0], tail.pos[1] - 1)))
        elif dx == 0 and dy == -1:
            self.body.append(cube((tail.pos[0], tail.pos[1] + 1)))
        self.body[-1].dirnx = dx
        self.body[-1].dirny = dy

    def draw(self, surface):
        for i, c in enumerate(self.body):
            c.draw(surface, eyes=(i == 0))

def randomSnack(rows, item):
    positions = item.body
    while True:
        x = random.randrange(1, rows - 1)
        y = random.randrange(1, rows - 1)
        if len(list(filter(lambda z: z.pos == (x, y), positions))) > 0:
            continue
        break
    return (x, y)

def ai_decide_move(s, snack_pos):
    """
    Strategi Kontrol Greedy Best-First Search dengan Rule Filter
    """
    head = s.head.pos
    body_positions = set([c.pos for c in s.body[:-1]]) if len(s.body) > 1 else set([c.pos for c in s.body])
    current_dir = s.get_dir_name()
    
    candidates = []
    priority = {'RIGHT': 0, 'DOWN': 1, 'LEFT': 2, 'UP': 3}
    
    for dir_name, (dx, dy) in DIRECTIONS.items():
        if len(s.body) > 1 and dir_name == OPPOSITE.get(current_dir):
            continue
        new_x = head[0] + dx
        new_y = head[1] + dy
        if not (0 <= new_x < rows and 0 <= new_y < rows):
            continue
        if (new_x, new_y) in body_positions:
            continue
            
        h_val = abs(new_x - snack_pos[0]) + abs(new_y - snack_pos[1])
        candidates.append((h_val, priority[dir_name], dx, dy))
        
    if not candidates:
        return s.dirnx, s.dirny
        
    candidates.sort(key=lambda x: (x[0], x[1]))
    best = candidates[0]
    return best[2], best[3]

def main():
    pygame.init()
    pygame.font.init()
    win = pygame.display.set_mode((width, height))
    pygame.display.set_caption("AI Snake Game Autopilot | [M: Mode AI/Manual | P: Pause | Q: Keluar]")
    
    s = snake((255, 0, 0), (10, 10))
    s.addCube()
    snack = cube(randomSnack(rows, s), color=(0, 255, 0))
    clock = pygame.time.Clock()
    
    auto_ai = True
    paused = False
    
    font = pygame.font.SysFont('sans', 16)
    
    while True:
        clock.tick(SPEED)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_q, pygame.K_ESCAPE):
                    pygame.quit()
                    sys.exit()
                elif event.key in (pygame.K_p, pygame.K_SPACE):
                    paused = not paused
                elif event.key == pygame.K_m:
                    auto_ai = not auto_ai
                elif not auto_ai and not paused:
                    if event.key in (pygame.K_LEFT, pygame.K_a):
                        s.change_dir(-1, 0)
                    elif event.key in (pygame.K_RIGHT, pygame.K_d):
                        s.change_dir(1, 0)
                    elif event.key in (pygame.K_UP, pygame.K_w):
                        s.change_dir(0, -1)
                    elif event.key in (pygame.K_DOWN, pygame.K_s):
                        s.change_dir(0, 1)
                        
        if not paused:
            if auto_ai:
                dx, dy = ai_decide_move(s, snack.pos)
                s.change_dir(dx, dy)
                
            s.move()
            headPos = s.head.pos
            if headPos[0] >= rows or headPos[0] < 0 or headPos[1] >= rows or headPos[1] < 0:
                s.reset((10, 10))
                s.addCube()
                snack = cube(randomSnack(rows, s), color=(0, 255, 0))
                
            if s.body[0].pos == snack.pos:
                s.addCube()
                snack = cube(randomSnack(rows, s), color=(0, 255, 0))
                
            for x in range(len(s.body)):
                if s.body[x].pos in list(map(lambda z: z.pos, s.body[x + 1:])):
                    s.reset((10, 10))
                    s.addCube()
                    snack = cube(randomSnack(rows, s), color=(0, 255, 0))
                    break
                    
        # Redraw
        win.fill((15, 23, 42))
        sizeBtwn = width // rows
        for l in range(rows):
            pygame.draw.line(win, (30, 41, 59), (l * sizeBtwn, 0), (l * sizeBtwn, width))
            pygame.draw.line(win, (30, 41, 59), (0, l * sizeBtwn), (width, l * sizeBtwn))
            
        s.draw(win)
        snack.draw(win)
        
        # HUD
        mode_text = "Mode: AI Autopilot (Greedy BFS)" if auto_ai else "Mode: Manual"
        h_val = abs(s.head.pos[0] - snack.pos[0]) + abs(s.head.pos[1] - snack.pos[1])
        info_surf = font.render(f"Skor: {len(s.body)} | h(n)={h_val} | {mode_text}", True, (255, 255, 255))
        win.blit(info_surf, (10, 10))
        
        if paused:
            overlay = pygame.Surface((width, height), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 160))
            win.blit(overlay, (0, 0))
            font_lg = pygame.font.SysFont('sans', 36, bold=True)
            p_text = font_lg.render("PAUSED", True, (255, 255, 0))
            win.blit(p_text, p_text.get_rect(center=(width // 2, height // 2 - 20)))
            
        pygame.display.update()

if __name__ == '__main__':
    main()
