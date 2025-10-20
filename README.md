# Conway's Game of Life

A Python implementation of John Conway's famous cellular automaton "Game of Life".

## Description

Conway's Game of Life is a zero-player game, meaning that its evolution is determined by its initial state, requiring no further input. The game consists of a grid of cells which, based on a few mathematical rules, can live, die or multiply.

### Rules

The universe of the Game of Life is an infinite, two-dimensional orthogonal grid of square cells, each of which is in one of two possible states, live or dead. Every cell interacts with its eight neighbors. At each step in time, the following transitions occur:

1. **Survival**: Any live cell with 2 or 3 live neighbors survives to the next generation
2. **Birth**: Any dead cell with exactly 3 live neighbors becomes a live cell
3. **Death**: Any live cell with fewer than 2 live neighbors dies (underpopulation)
4. **Death**: Any live cell with more than 3 live neighbors dies (overpopulation)

## Features

- **Interactive Console Interface**: Add patterns, toggle cells, and control simulation
- **Pre-defined Patterns**: Includes classic patterns like gliders, oscillators, and spaceships
- **Flexible Grid Size**: Customizable width and height
- **Pattern Library**: Easy-to-use pattern system with popular configurations
- **Command Line Options**: Run specific patterns or demonstrations

## Installation

1. Clone or download this repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Basic Usage

Run the game in interactive mode:
```bash
python main.py
```

### Command Line Options

```bash
python main.py --help
```

Available options:
- `--demo`: Run pattern demonstrations
- `--interactive`: Start in interactive mode
- `--pattern <name>`: Run a specific pattern
- `--width <n>`: Set grid width (default: 50)
- `--height <n>`: Set grid height (default: 30)
- `--generations <n>`: Number of generations to run (default: 100)
- `--delay <f>`: Delay between generations in seconds (default: 0.1)

### Examples

Run a glider pattern:
```bash
python main.py --pattern glider
```

Run pattern demonstrations:
```bash
python main.py --demo
```

Run with custom grid size:
```bash
python main.py --width 80 --height 50 --pattern gun
```

### Interactive Mode Commands

When in interactive mode, use these commands:

- `pattern <name> <x> <y>` - Add a pattern at position (x, y)
- `cell <x> <y>` - Toggle cell at position (x, y)
- `clear` - Clear the grid
- `run [gens] [delay]` - Run simulation
- `step` - Advance one generation
- `display` - Show current grid
- `patterns` - List available patterns
- `quit` - Exit

### Available Patterns

- **glider** - A small pattern that travels diagonally across the grid
- **blinker** - A simple oscillator that alternates between horizontal and vertical
- **block** - A stable 2x2 square (still life)
- **beehive** - A stable hexagonal pattern (still life)
- **toad** - A period-2 oscillator
- **beacon** - A period-2 oscillator
- **lwss** - Lightweight spaceship that travels horizontally
- **gun** - Gosper glider gun that continuously produces gliders

## File Structure

```
conways-game-of-life/
├── main.py           # Main executable script
├── game_of_life.py   # Core Game of Life implementation
├── patterns.py       # Pattern definitions and utilities
├── requirements.txt  # Python dependencies
└── README.md        # This documentation
```

## Implementation Details

### Core Classes

#### `GameOfLife`
- Manages the game grid and evolution logic
- Handles cell state transitions according to Conway's rules
- Provides methods for display and simulation control

#### `Patterns`
- Static class containing predefined pattern definitions
- Utility methods for adding patterns to game instances
- Extensible design for adding new patterns

### Key Features

- **Efficient Implementation**: Uses NumPy for fast array operations
- **Clear Display**: Console-based visualization with Unicode characters
- **Interactive Controls**: Real-time pattern placement and simulation control
- **Extensible Patterns**: Easy to add new patterns to the library

## Examples and Interesting Patterns

### Glider
A small pattern that moves diagonally across the grid:
```
 █
  █
███
```

### Glider Gun
The famous Gosper glider gun that continuously produces gliders, demonstrating that finite patterns can have unlimited growth.

### Oscillators
Patterns that repeat their configuration after a fixed number of generations:
- **Blinker**: Period 2 (alternates between | and ---)
- **Toad**: Period 2 
- **Beacon**: Period 2

## Contributing

Feel free to add new patterns, improve the visualization, or enhance the interactive features. Some ideas for contributions:

- Add more classic patterns (pentominos, pulsars, etc.)
- Implement different boundary conditions (toroidal, infinite)
- Add pattern saving/loading functionality
- Create a graphical interface using pygame or tkinter
- Add pattern statistics (period detection, population tracking)

## License

This project is open source and available under the MIT License.

## References

- [Wikipedia: Conway's Game of Life](https://en.wikipedia.org/wiki/Conway%27s_Game_of_Life)
- [LifeWiki](https://www.conwaylife.com/wiki/Main_Page)
- [Original paper by John Conway](https://web.stanford.edu/class/sts145/Library/life.pdf)