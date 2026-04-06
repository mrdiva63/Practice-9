import pygame
from player import MusicPlayer

pygame.init()
pygame.mixer.init()

screen = pygame.display.set_mode((500, 300))
pygame.display.set_caption("Music Player")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)
playlist = [
    "music/rainforest.wav",
    "music/rainforest2.wav"
]
player = MusicPlayer(playlist)
current = 0


done = False

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

        if event.type == pygame.KEYDOWN:
          if event.key == pygame.K_p:
            player.play()

          if event.key == pygame.K_s:
            player.stop()

          if event.key == pygame.K_n:
            player.next()

          if event.key == pygame.K_b:
            player.previous()

          if event.key == pygame.K_q:
            done = True
            screen.fill((30, 30, 30))

    text = font.render(f"Track: {playlist[current]}", True, (255, 255, 255))
    screen.blit(text, (50, 120))

    pygame.display.flip()
    clock.tick(60)
pygame.quit()