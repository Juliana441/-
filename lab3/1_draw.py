import pygame
from pygame.draw import *

pygame.init()

FPS = 30
screen = pygame.display.set_mode((400, 400))

# Фон
rect(screen, (255, 255, 255), (0, 0, 400, 400))

# Лицо (желтый круг)
circle(screen, (255, 255, 0), (200, 200), 150)
# Контур лица
circle(screen, (0, 0, 0), (200, 200), 150, 3)

# Левый глаз (белый круг)
circle(screen, (255, 255, 255), (140, 160), 30)
circle(screen, (0, 0, 0), (140, 160), 30, 2)
# Зрачок левого глаза
circle(screen, (0, 0, 0), (140, 160), 15)

# Правый глаз (белый круг)
circle(screen, (255, 255, 255), (260, 160), 30)
circle(screen, (0, 0, 0), (260, 160), 30, 2)
# Зрачок правого глаза
circle(screen, (0, 0, 0), (260, 160), 15)

# Рот (злая дуга)
# Рисуем линию от левого угла рта к правому через низ (используем lines или polygon)
# Проще всего нарисовать несколько линий, чтобы получилась дуга вниз
polygon(screen, (0, 0, 0), [(130, 250), (200, 280), (270, 250)], 5)
# Если нужна просто линия, можно использовать arc, но polygon проще для новичков

# Брови (наклоненные к центру для злого взгляда)
line(screen, (0, 0, 0), (110, 120), (160, 140), 5) # Левая бровь
line(screen, (0, 0, 0), (290, 120), (240, 140), 5) # Правая бровь

pygame.display.update()
clock = pygame.time.Clock()
finished = False

while not finished:
    clock.tick(FPS)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            finished = True

pygame.quit()
