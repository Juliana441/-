import pygame
from pygame.draw import *
from random import randint
import json
import os

pygame.init()

# --- НАСТРОЙКИ ---
FPS = 60
SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 900
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

# Цвета
RED = (255, 0, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)
MAGENTA = (255, 0, 255)
CYAN = (0, 255, 255)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
COLORS = [RED, BLUE, YELLOW, GREEN, MAGENTA, CYAN]

# Файл для рекордов
SCORE_FILE = 'highscores.json'

# --- КЛАССЫ МИШЕНЕЙ ---

class Ball:
    """Класс обычного шарика. Двигается и отражается от стен."""
    def __init__(self):
        self.x = randint(100, SCREEN_WIDTH - 100)
        self.y = randint(100, SCREEN_HEIGHT - 100)
        self.r = randint(20, 50)
        self.color = COLORS[randint(0, len(COLORS)-1)]
        self.vx = randint(-5, 5)
        self.vy = randint(-5, 5)
        self.points = 1 # Очков за попадание

    def move(self):
        """Двигает шарик и отражает от стен."""
        self.x += self.vx
        self.y += self.vy
        if self.x - self.r <= 0 or self.x + self.r >= SCREEN_WIDTH:
            self.vx = -self.vx
        if self.y - self.r <= 0 or self.y + self.r >= SCREEN_HEIGHT:
            self.vy = -self.vy

    def draw(self, surface):
        """Рисует шарик."""
        circle(surface, self.color, (self.x, self.y), self.r)

    def check_hit(self, pos):
        """Проверяет, попал ли клик в шарик."""
        mx, my = pos
        dist = ((mx - self.x)**2 + (my - self.y)**2)**0.5
        return dist <= self.r

class Square:
    """Класс квадратной мишени. Двигается быстрее и дает больше очков."""
    def __init__(self):
        self.size = randint(40, 70)
        self.x = randint(100, SCREEN_WIDTH - 100)
        self.y = randint(100, SCREEN_HEIGHT - 100)
        self.color = (randint(100, 255), randint(100, 255), randint(100, 255))
        # Квадрат двигается по диагонали быстрее
        self.vx = randint(-8, 8)
        self.vy = randint(-8, 8)
        self.points = 3 # Больше очков!

    def move(self):
        """Двигает квадрат."""
        self.x += self.vx
        self.y += self.vy
        if self.x - self.size <= 0 or self.x + self.size >= SCREEN_WIDTH:
            self.vx = -self.vx
        if self.y - self.size <= 0 or self.y + self.size >= SCREEN_HEIGHT:
            self.vy = -self.vy

    def draw(self, surface):
        """Рисует квадрат."""
        rect(surface, self.color, (self.x - self.size, self.y - self.size, self.size*2, self.size*2))

    def check_hit(self, pos):
        """Проверяет попадание (для простоты считаем как круг, но можно и точно по квадрату)."""
        mx, my = pos
        return (self.x - self.size <= mx <= self.x + self.size) and \
               (self.y - self.size <= my <= self.y + self.size)

# --- ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ ---

def load_scores():
    """Загружает таблицу рекордов из файла."""
    if os.path.exists(SCORE_FILE):
        with open(SCORE_FILE, 'r') as f:
            return json.load(f)
    return []

def save_score(name, score):
    """Сохраняет новый рекорд в файл."""
    scores = load_scores()
    scores.append({"name": name, "score": score})
    scores = sorted(scores, key=lambda x: x['score'], reverse=True)[:5] # Топ-5
    with open(SCORE_FILE, 'w') as f:
        json.dump(scores, f)
    return scores

# --- ОСНОВНАЯ ИГРА ---

def main():
    clock = pygame.time.Clock()
    finished = False
    score = 0
    player_name = "Player"
    
    # Создаем начальные мишени (3 шарика и 1 квадрат)
    targets = [Ball() for _ in range(3)] + [Square()]
    
    font = pygame.font.SysFont('Arial', 36)
    small_font = pygame.font.SysFont('Arial', 24)

    # Загружаем рекорды для отображения
    highscores = load_scores()

    while not finished:
        clock.tick(FPS)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                finished = True
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1: # Левая кнопка
                    # Проверяем попадание по всем мишеням
                    for i, t in enumerate(targets):
                        if t.check_hit(event.pos):
                            score += t.points
                            # Удаляем старую мишень и создаем новую
                            targets.pop(i)
                            if isinstance(t, Ball):
                                targets.append(Ball())
                            else:
                                targets.append(Square())
                            break # Обрабатываем только одно попадание за клик

        # Двигаем мишени
        for t in targets:
            t.move()

        # Рисуем всё
        screen.fill(BLACK)
        for t in targets:
            t.draw(screen)

        # Отображаем счет
        score_text = font.render(f"Score: {score}", True, WHITE)
        screen.blit(score_text, (20, 20))

        # Отображаем таблицу рекордов (справа)
        hs_text = small_font.render("Top-5:", True, YELLOW)
        screen.blit(hs_text, (SCREEN_WIDTH - 200, 20))
        for i, rec in enumerate(highscores):
            line = small_font.render(f"{i+1}. {rec['name']}: {rec['score']}", True, WHITE)
            screen.blit(line, (SCREEN_WIDTH - 200, 60 + i*30))

        pygame.display.update()

    # --- КОНЕЦ ИГРЫ ---
    # Сохраняем рекорд перед выходом
    if score > 0:
        # В реальной игре здесь можно запросить имя, но для простоты пишем "Player"
        save_score(player_name, score)
        print(f"Игра окончена! Ваш счет: {score}")

    pygame.quit()

if __name__ == "__main__":
    main()
