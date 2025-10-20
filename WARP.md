# WARP.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Project Overview

This is a Python implementation of Conway's Game of Life - a cellular automaton simulation. The project consists of three core modules working together to provide both programmatic and interactive experiences with the famous zero-player game.

## Architecture

### Core Components

- **`game_of_life.py`** - The main `GameOfLife` class that handles:
  - Grid state management using NumPy arrays
  - Game rule implementation (birth, death, survival)
  - Generation advancement and neighbor counting
  - Console-based visualization with Unicode characters

- **`patterns.py`** - The `Patterns` static class containing:
  - Predefined classic patterns (glider, oscillators, spaceships, etc.)
  - Pattern retrieval and validation logic
  - Utility methods for adding patterns to game instances

- **`main.py`** - Entry point providing:
  - Command-line argument parsing
  - Interactive mode with command processor
  - Pattern demonstration mode
  - Simulation control (generations, delay, grid size)

### Data Flow

The game operates on a simple cycle:
1. Current grid state (NumPy 2D array)
2. Neighbor counting for each cell
3. Rule application to create next generation
4. Grid state update and display

## Common Development Tasks

### Running the Application

```bash
# Interactive mode (default)
python main.py

# Run specific pattern
python main.py --pattern glider --width 40 --height 30

# Pattern demonstrations
python main.py --demo

# Custom simulation parameters
python main.py --pattern gun --generations 200 --delay 0.05
```

### Installation and Setup

```bash
pip install -r requirements.txt
```

### Interactive Mode Commands

When in interactive mode (`python main.py --interactive`):
- `pattern <name> <x> <y>` - Add pattern at coordinates
- `cell <x> <y>` - Toggle individual cell
- `run [generations] [delay]` - Start simulation
- `step` - Advance one generation
- `display` - Show current grid
- `clear` - Reset grid
- `patterns` - List available patterns

### Available Patterns

Core patterns included: `glider`, `blinker`, `block`, `beehive`, `toad`, `beacon`, `lwss`, `gun`

## Key Implementation Details

### Grid Coordinate System
- Uses (x, y) coordinates where (0,0) is top-left
- Grid boundaries are enforced - no wraparound
- Cells outside boundaries are treated as dead

### Pattern Definition Format
Patterns are defined as lists of (x, y) tuples representing live cells relative to a starting position:
```python
def new_pattern():
    return [(0, 0), (1, 0), (0, 1)]  # L-shape
```

### Performance Considerations
- Uses NumPy arrays for efficient grid operations
- Neighbor counting is the computational bottleneck
- Grid size directly impacts performance (O(width × height) per generation)

## Development Notes

- No formal test suite currently exists
- Console clearing uses OS-specific commands (`clear`/`cls`)
- Error handling focuses on user input validation
- Pattern validation happens at runtime through the Patterns class
- Generation counter tracks simulation progress

## Extending the Codebase

### Adding New Patterns
1. Add static method to `Patterns` class returning coordinate list
2. Update the `get_pattern()` method's pattern dictionary
3. Pattern coordinates should be relative to (0,0)

### Modifying Game Rules
The core rules are implemented in `GameOfLife.next_generation()` - modify the neighbor count conditions to experiment with different cellular automaton rules.

### Display Improvements
Current visualization uses `█` (full block) for live cells and spaces for dead cells. The `display()` method in `GameOfLife` can be modified for different visual representations.