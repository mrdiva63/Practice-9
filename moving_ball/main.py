import pygame
from ball import Ball

pygame.init()
screen = pygame.display.set_mode((400, 300))
clock = pygame.time.Clock()
ball = Ball(200, 150)


done = False
speed = 5 
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    keys = pygame.key.get_pressed()

    ball.move(keys)
    ball.check_bounds(400, 300)

    screen.fill((255, 255, 255))
    ball.draw(screen)


    pygame.display.flip()
    clock.tick(60)
       

pygame.quit()