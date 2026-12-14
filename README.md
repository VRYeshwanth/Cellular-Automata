# Cellular Automata

A cellular automata simulation playground built from scratch using Python, NumPy and Pygame. The project explores how simple rules governing individual cells can give rise to complex and emergent patterns.

The current implementation features Conway's Game of Life with interactive simulation controls and real-time statistics.

## Conway's Game of Life

Conway's Game of Life is a zero-player cellular automaton introduced by mathematician John Conway in 1970. It consists of a two-dimensional grid of cells, each of which can be either alive or dead.

The state of each cell in the next generation is determined by four rules:

1. **Underpopulation:** A living cell with fewer than two living neighbours dies.
2. **Survival:** A living cell with two or three living neighbours survives.
3. **Overpopulation:** A living cell with more than three living neighbours dies.
4. **Reproduction:** A dead cell with exactly three living neighbours becomes alive.

All cells are updated simultaneously at each generation.

## Current Features

### Simulation

- NumPy-based two-dimensional cellular grid.
- Randomized initial cell population.
- Real-time visualization using Pygame.
- Finite boundary handling.
- Simultaneous generation updates.
- Independent rendering and simulation frequencies.
- Automatic simulation at 10 generations per second.
- Configurable window dimensions and cell size through source constants.

### Interactive Controls

- Pause and resume automatic simulation.
- Toggle individual cells using the mouse.
- Advance the simulation one generation at a time.
- Clear the entire grid.
- Randomize the cell population.
- Restrict manual grid modifications to the paused state.

### Simulation Statistics

- Current simulation status (Running or Paused).
- Generation counter.
- Living cell population counter.
- Real-time statistics displayed in the application window title.

## Controls

| Input | Action |
| --- | --- |
| Space | Pause or resume the simulation |
| Left Mouse Button | Toggle individual cells |
| N | Advance one generation |
| C | Clear the grid |
| R | Randomize the grid |

The simulation starts in a paused state. Cell editing, single-generation stepping, clearing and randomization are available only while the simulation is paused.

## Tech Stack

- **Python** — Core simulation logic.
- **NumPy** — Grid representation and manipulation.
- **Pygame** — Visualization, event handling and simulation timing.

## Installation

Clone the repository:

```bash
git clone https://github.com/VRYeshwanth/Cellular-Automata.git
cd Cellular-Automata
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the simulation:

```bash
python main.py
```

## Version History

| Version | Description |
| --- | --- |
| v0.1.0 | Initial implementation of Conway's Game of Life with automatic generation updates. |
| v0.2.0 | Interactive simulation controls and real-time simulation statistics. |

