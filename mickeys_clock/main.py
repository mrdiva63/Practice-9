import pygame
import datetime
import os
from clock import draw_clock



pygame.init()
screen = pygame.display.set_mode((400, 300))
clock = pygame.time.Clock()

hand = pygame.image.load("images/right_hand.png")
minute_hand = pygame.image.load("images/left_hand.png")
mickey = pygame.image.load("images/mickey.png")
pygame.display.set_caption("Mickey Mouse Clock")
mickey = pygame.transform.scale(mickey, (400, 300))
hand = pygame.transform.scale(hand, (280, 280))
minute_hand = pygame.transform.scale(minute_hand, (240, 240))


done = False

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    screen.fill((255, 255, 255))
    
    pygame.draw.circle(screen, (0, 0, 0), (200, 150), 5)
    

    screen.blit(mickey, (0, 0))  
    draw_clock(screen, hand, minute_hand, (200, 150))
  

    pygame.display.flip()   
    clock.tick(60)


pygame.quit()