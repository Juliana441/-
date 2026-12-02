import pygame
from pygame.draw import *

pygame.init()

FPS = 30
screen = pygame.display.set_mode((400, 400))

# Небо
rect(screen, (135, 206, 235), (0, 0, 400, 300))
# Трава
rect(screen, (34, 139, 34), (0, 300, 400, 100))

# Дом (стена)
rect(screen, (139, 69, 19), (100, 200, 200, 150))
# Крыша (треугольник)
polygon(screen, (178, 34, 34), [(90, 200), (200, 100), (310, 200)])
# Дверь
rect(screen, (101, 67, 33), (170, 250, 60, 100))
# Окно
rect(screen, (255, 255, 255), (130, 230, 40, 40))
rect(screen, (0, 0, 0), (130, 230, 40, 40), 2)
# Солнце
circle(screen, (255, 223, 0), (320, 60), 40)

pygame.display.update()
clock = pygame.time.Clock()
finished = False

while not finished:
    clock.tick(FPS)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            finished = True

pygame.quit()
