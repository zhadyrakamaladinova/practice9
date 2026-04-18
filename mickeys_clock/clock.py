import pygame
import datetime
import math
import os

pygame.init()
screen = pygame.display.set_mode((1200, 700))
WHITE = (255, 255, 255)

base = r'C:\Users\Acer\Desktop\Practice09\mickeys_clock\images'
image_surface = pygame.image.load(os.path.join(base, 'clock.png')).convert_alpha()
mickey      = pygame.image.load(os.path.join(base, 'mUmrP.png')).convert_alpha()
hand_l      = pygame.image.load(os.path.join(base, 'hand_left_centered.png')).convert_alpha()
hand_r      = pygame.image.load(os.path.join(base, 'hand_right_centered.png')).convert_alpha()

resized_image = pygame.transform.scale(image_surface, (800, 600))
res_mickey    = pygame.transform.scale(mickey, (350, 350))
hand_l_base   = pygame.transform.scale(hand_l, (120, 120))
hand_r_base   = pygame.transform.scale(hand_r, (150, 150))

CLOCK_CENTER = (600, 340)

def draw_hand(surface, hand_img, angle_deg):
    
    angle_rad = math.radians(angle_deg)
    w, h = hand_img.get_size()

    pivot_offset = h * 0.1

    dist = h / 2 - pivot_offset

    offset_x = math.sin(angle_rad) * dist
    offset_y = -math.cos(angle_rad) * dist

    rotated = pygame.transform.rotate(hand_img, -angle_deg)
    rw, rh = rotated.get_size()

    x = CLOCK_CENTER[0] + offset_x - rw / 2
    y = CLOCK_CENTER[1] + offset_y - rh / 2

    surface.blit(rotated, (x, y))

clock = pygame.time.Clock()
done = False

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    now = datetime.datetime.now()
    m = now.minute
    s = now.second

    
    minutes_angle = m * 6 + s * 0.1
    seconds_angle = s * 6

    screen.fill(WHITE)

    image_rect = resized_image.get_rect(center=CLOCK_CENTER)
    screen.blit(resized_image, image_rect)

    mic_rect = res_mickey.get_rect(center=CLOCK_CENTER)
    screen.blit(res_mickey, mic_rect)

    draw_hand(screen, hand_r_base, minutes_angle)  
    draw_hand(screen, hand_l_base, seconds_angle)  

    pygame.display.flip()
    clock.tick(60)

pygame.quit()