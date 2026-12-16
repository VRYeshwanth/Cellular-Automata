import pygame
from config import WINDOW_WIDTH, WINDOW_HEIGHT

start_rect = pygame.Rect(0, 0, 150, 50)
start_rect.center = (WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2)


def drawHomeScreen(screen):
    screen.fill("black")

    main_font = pygame.font.Font(None, size=48)
    main_title = main_font.render("Game of Life", True, "white")
    main_rect = main_title.get_rect(
        center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 4)
    )
    screen.blit(main_title, main_rect)

    pygame.draw.rect(screen, "white", start_rect)

    btn_font = pygame.font.Font(None, size=24)
    btn_text = btn_font.render("Start Simulation", True, "black")
    btn_rect = btn_text.get_rect(center=start_rect.center)
    screen.blit(btn_text, btn_rect)


def handleHomeEvent(event):
    if event.type == pygame.MOUSEBUTTONDOWN:
        if event.button == 1:
            if start_rect.collidepoint(event.pos):
                return "simulation"

    return "home"