import math
import random
import sys
import pygame

width = 500
height = 500

cols = 25
rows = 20
SPEED = 6  # Kecepatan game (FPS) - ubah angka ini untuk mengatur kecepatan


class cube():
    rows = 20
    w = 500

    def __init__(self, start, dirnx=1, dirny=0, color=(255, 0, 0)):
        self.pos = start
        self.dirnx = dirnx
        self.dirny = dirny  # "L", "R", "U", "D"
        self.color = color

    def move(self, dirnx, dirny):
        self.dirnx = dirnx
        self.dirny = dirny
        self.pos = (self.pos[0] + self.dirnx, self.pos[1] + self.dirny)

    def draw(self, surface, eyes=False):
        dis = self.w // self.rows
        i = self.pos[0]
        j = self.pos[1]

        pygame.draw.rect(surface, self.color, (i * dis + 1, j * dis + 1, dis - 2, dis - 2))
        if eyes:
            centre = dis // 2
            radius = 3
            circleMiddle = (i * dis + centre - radius, j * dis + 8)
            circleMiddle2 = (i * dis + dis - radius * 2, j * dis + 8)
            pygame.draw.circle(surface, (0, 0, 0), circleMiddle, radius)
            pygame.draw.circle(surface, (0, 0, 0), circleMiddle2, radius)


class snake():
    def __init__(self, color, pos):
        # pos is given as coordinates on the grid ex (1,5)
        self.color = color
        self.head = cube(pos)
        self.body = [self.head]
        self.turns = {}
        self.dirnx = 0
        self.dirny = 1

    def change_dir(self, dirnx, dirny):
        # Mencegah ular berbalik arah 180 derajat langsung ke tubuhnya sendiri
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
            if i == 0:
                c.draw(surface, True)
            else:
                c.draw(surface)


def redrawWindow(surface, is_paused=False):
    surface.fill((0, 0, 0))
    drawGrid(width, rows, surface)
    s.draw(surface)
    snack.draw(surface)

    # Tampilkan Skor
    font_small = pygame.font.SysFont('sans', 18)
    score_surf = font_small.render(f"Score: {len(s.body)}", True, (255, 255, 255))
    surface.blit(score_surf, (10, 10))

    # Tampilan overlay saat game di-pause
    if is_paused:
        overlay = pygame.Surface((width, height), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 160))
        surface.blit(overlay, (0, 0))

        font_large = pygame.font.SysFont('sans', 42, bold=True)
        pause_surf = font_large.render("PAUSED", True, (255, 255, 0))
        pause_rect = pause_surf.get_rect(center=(width // 2, height // 2 - 30))
        surface.blit(pause_surf, pause_rect)

        font_msg = pygame.font.SysFont('sans', 18)
        resume_surf = font_msg.render("Tekan P / SPACE untuk Lanjut", True, (255, 255, 255))
        resume_rect = resume_surf.get_rect(center=(width // 2, height // 2 + 15))
        surface.blit(resume_surf, resume_rect)

        quit_surf = font_msg.render("Tekan Q / ESC untuk Keluar", True, (200, 200, 200))
        quit_rect = quit_surf.get_rect(center=(width // 2, height // 2 + 45))
        surface.blit(quit_surf, quit_rect)

    pygame.display.update()


def drawGrid(w, rows, surface):
    sizeBtwn = w // rows

    x = 0
    y = 0
    for l in range(rows):
        x = x + sizeBtwn
        y = y + sizeBtwn

        pygame.draw.line(surface, (40, 40, 40), (x, 0), (x, w))
        pygame.draw.line(surface, (40, 40, 40), (0, y), (w, y))


def randomSnack(rows, item):
    positions = item.body

    while True:
        x = random.randrange(1, rows - 1)
        y = random.randrange(1, rows - 1)
        if len(list(filter(lambda z: z.pos == (x, y), positions))) > 0:
            continue
        else:
            break

    return (x, y)


def main():
    global s, snack, win
    pygame.init()
    pygame.font.init()
    win = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Snake Game | P: Pause | Q/ESC: Keluar")

    s = snake((255, 0, 0), (10, 10))
    s.addCube()
    snack = cube(randomSnack(rows, s), color=(0, 255, 0))
    clock = pygame.time.Clock()
    paused = False

    while True:
        clock.tick(SPEED)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                # Keybind Stop / Keluar
                if event.key in (pygame.K_q, pygame.K_ESCAPE):
                    pygame.quit()
                    sys.exit()
                # Keybind Pause / Resume
                elif event.key in (pygame.K_p, pygame.K_SPACE):
                    paused = not paused
                # Kontrol Arah (Arrow Keys atau WASD)
                elif not paused:
                    if event.key in (pygame.K_LEFT, pygame.K_a):
                        s.change_dir(-1, 0)
                    elif event.key in (pygame.K_RIGHT, pygame.K_d):
                        s.change_dir(1, 0)
                    elif event.key in (pygame.K_UP, pygame.K_w):
                        s.change_dir(0, -1)
                    elif event.key in (pygame.K_DOWN, pygame.K_s):
                        s.change_dir(0, 1)

        if not paused:
            s.move()
            headPos = s.head.pos
            if headPos[0] >= 20 or headPos[0] < 0 or headPos[1] >= 20 or headPos[1] < 0:
                print("Score:", len(s.body))
                s.reset((10, 10))

            if s.body[0].pos == snack.pos:
                s.addCube()
                snack = cube(randomSnack(rows, s), color=(0, 255, 0))

            for x in range(len(s.body)):
                if s.body[x].pos in list(map(lambda z: z.pos, s.body[x + 1:])):
                    print("Score:", len(s.body))
                    s.reset((10, 10))
                    break

        redrawWindow(win, is_paused=paused)


if __name__ == "__main__":
    main()
    

    
