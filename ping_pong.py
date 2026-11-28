import pygame
pygame.init()
clock = pygame.time.Clock()
win_height = 500
win_width = 700
window = pygame.display.set_mode((win_height, win_width))
BLACK = (0, 0, 0)

window.fill(BLACK)


game = True
finish = False

while game:
    pygame.display.update()
    clock.tick(60)
