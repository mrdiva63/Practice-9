import pygame
import datetime

def draw_clock(screen, hand, minute_hand, center):
    now = datetime.datetime.now()

    seconds = now.second
    minutes = now.minute

    sec_angle = seconds * 6
    min_angle = (minutes + seconds / 60) * 6

    rotated_sec = pygame.transform.rotate(hand, -sec_angle)
    rect_sec = rotated_sec.get_rect(center=center)

    rotated_min = pygame.transform.rotate(minute_hand, -min_angle)
    rect_min = rotated_min.get_rect(center=center)

    screen.blit(rotated_min, rect_min)
    screen.blit(rotated_sec, rect_sec)