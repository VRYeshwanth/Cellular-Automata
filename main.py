import pygame
import numpy as np

from config import BLOCK_SIZE, WINDOW_WIDTH, WINDOW_HEIGHT
from simulation import drawGrid, changeCellColor, nextGeneration

def main():
    grid = np.random.randint(low=0, high=2, size=(WINDOW_WIDTH // BLOCK_SIZE, WINDOW_HEIGHT // BLOCK_SIZE))
    
    pygame.init()

    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    clock = pygame.time.Clock()
    running = True
    paused = True

    genCount = 0
    aliveCount = np.sum(grid)

    NEXTGEN_EVENT = pygame.event.custom_type()

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == NEXTGEN_EVENT:
                if not paused:
                    grid = nextGeneration(grid)
                    genCount += 1
                    aliveCount = np.sum(grid)

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    paused = not paused
                    if paused:
                        pygame.time.set_timer(NEXTGEN_EVENT, 0)
                    else:
                        pygame.time.set_timer(NEXTGEN_EVENT, 100)

                elif paused and event.key == pygame.K_n:
                    grid = nextGeneration(grid)
                    genCount += 1
                    aliveCount = np.sum(grid)

                elif paused and event.key == pygame.K_c:
                    genCount = 0
                    aliveCount = 0
                    grid.fill(0)

                elif paused and event.key == pygame.K_r:
                    grid = np.random.randint(
                        low=0,
                        high=2,
                        size=grid.shape
                    )
                    genCount = 0
                    aliveCount = np.sum(grid)

            elif paused and event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    changeCellColor(grid, event.pos)
                    aliveCount = np.sum(grid)

        status = "Paused" if paused else "Running"

        pygame.display.set_caption(f"Game of Life | {status} | Gen: {genCount} | Alive: {aliveCount}")

        screen.fill("black")
        drawGrid(grid, screen)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()