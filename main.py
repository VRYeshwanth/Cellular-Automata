import pygame
import numpy as np

WINDOW_WIDTH = 500
WINDOW_HEIGHT = 500
BLOCK_SIZE = 20

grid = np.random.randint(
    low=0,
    high=2,
    size=(WINDOW_WIDTH // BLOCK_SIZE, WINDOW_HEIGHT // BLOCK_SIZE)
)

def drawGrid(grid):
    for i in range(grid.shape[0]):
        for j in range(grid.shape[1]):
            rect = pygame.Rect(i * BLOCK_SIZE, j * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE)
            
            if grid[i][j] == 1:
                pygame.draw.rect(screen, "white", rect, 0)
            else:
                pygame.draw.rect(screen, "black", rect, 0)


def changeCellColor(grid, pos):
    xpos, ypos = pos

    x = xpos // BLOCK_SIZE
    y = ypos // BLOCK_SIZE

    if grid[x][y] == 1:
        print(f"Cell block (x = {x}, y = {y}) changed to black")
    else:
        print(f"Cell block (x = {x}, y = {y}) changed to white")

    grid[x][y] ^= 1

def countNeighbours(grid, x, y):
    alive = -grid[x][y]
    for i in range(x-1, x+2):
        for j in range(y-1, y+2):
            if i < 0 or i >= grid.shape[0] or j < 0 or j >= grid.shape[1]:
                continue
            alive += grid[i][j]

    return alive

def nextGeneration(grid):
    newGrid = np.zeros(shape=(grid.shape[0], grid.shape[1]), dtype=int)

    for i in range(0, grid.shape[0]):
        for j in range(0, grid.shape[1]):
            aliveNeighbours = countNeighbours(grid, i, j)

            if grid[i][j] == 1:
                if aliveNeighbours == 2 or aliveNeighbours == 3:
                    newGrid[i][j] = 1
            else:
                if aliveNeighbours == 3:
                    newGrid[i][j] = 1

    return newGrid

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
    drawGrid(grid)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()