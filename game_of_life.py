import numpy as np
import time
import os


class GameOfLife:
    """Conway's Game of Life implementation."""
    
    def __init__(self, width=50, height=30):
        """Initialize the game with given dimensions."""
        self.width = width
        self.height = height
        self.grid = np.zeros((height, width), dtype=int)
        self.generation = 0
    
    def set_cell(self, x, y, state=1):
        """Set the state of a cell."""
        if 0 <= y < self.height and 0 <= x < self.width:
            self.grid[y, x] = state
    
    def get_neighbors(self, x, y):
        """Count the number of live neighbors for a cell."""
        count = 0
        for dy in [-1, 0, 1]:
            for dx in [-1, 0, 1]:
                if dx == 0 and dy == 0:
                    continue
                nx, ny = x + dx, y + dy
                if 0 <= nx < self.width and 0 <= ny < self.height:
                    count += self.grid[ny, nx]
        return count
    
    def next_generation(self):
        """Advance to the next generation."""
        new_grid = np.zeros_like(self.grid)
        
        for y in range(self.height):
            for x in range(self.width):
                neighbors = self.get_neighbors(x, y)
                current_cell = self.grid[y, x]
                
                # Conway's rules:
                # 1. Any live cell with 2-3 neighbors survives
                # 2. Any dead cell with exactly 3 neighbors becomes alive
                # 3. All other cells die or stay dead
                if current_cell == 1:
                    if neighbors in [2, 3]:
                        new_grid[y, x] = 1
                else:
                    if neighbors == 3:
                        new_grid[y, x] = 1
        
        self.grid = new_grid
        self.generation += 1
    
    def clear(self):
        """Clear the grid."""
        self.grid = np.zeros((self.height, self.width), dtype=int)
        self.generation = 0
    
    def display(self):
        """Display the current state of the grid."""
        os.system('clear' if os.name == 'posix' else 'cls')
        print(f"Generation: {self.generation}")
        print("+" + "-" * self.width + "+")
        
        for row in self.grid:
            line = "|"
            for cell in row:
                line += "█" if cell == 1 else " "
            line += "|"
            print(line)
        
        print("+" + "-" * self.width + "+")
    
    def run_simulation(self, generations=100, delay=0.1):
        """Run the simulation for a specified number of generations."""
        for _ in range(generations):
            self.display()
            time.sleep(delay)
            self.next_generation()