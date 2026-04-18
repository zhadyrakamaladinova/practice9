import pygame
from clock import MickeysClock

pygame.init()
screen = pygame.display.set_mode((1200, 700))
pygame.display.set_caption("Mickey's Clock")

WHITE = (255, 255, 255)
images_path = r"C:\Users\Acer\Desktop\Practice09\mickeys_clock\images"

mickey_clock = MickeysClock(screen, images_path)

clock = pygame.time.Clock()
done = False

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    screen.fill(WHITE)
    mickey_clock.draw()

    pygame.display.flip()
    clock.tick(60)

pygame.quit()