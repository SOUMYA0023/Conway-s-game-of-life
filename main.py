#!/usr/bin/env python3
"""
Conway's Game of Life - Main executable script.

This script demonstrates various patterns and allows interactive exploration
of Conway's Game of Life.
"""

from game_of_life import GameOfLife
from patterns import Patterns
import argparse
import sys


def demo_patterns():
    """Demonstrate various Game of Life patterns."""
    print("Conway's Game of Life - Pattern Demonstrations")
    print("=" * 50)
    
    patterns_to_demo = [
        ('blinker', 'Blinker (oscillates between vertical and horizontal)'),
        ('toad', 'Toad (period-2 oscillator)'),
        ('beacon', 'Beacon (period-2 oscillator)'),
        ('glider', 'Glider (travels diagonally)'),
    ]
    
    for pattern_name, description in patterns_to_demo:
        print(f"\nDemonstrating: {description}")
        input("Press Enter to continue...")
        
        game = GameOfLife(width=20, height=15)
        Patterns.add_pattern_to_game(game, pattern_name, 5, 5)
        
        try:
            game.run_simulation(generations=20, delay=0.3)
        except KeyboardInterrupt:
            print("\nDemo interrupted.")
            break
        
        input("\nPress Enter for next pattern...")


def interactive_mode():
    """Interactive mode for exploring Game of Life."""
    print("Conway's Game of Life - Interactive Mode")
    print("=" * 40)
    print("Commands:")
    print("  pattern <name> <x> <y> - Add a pattern at position (x, y)")
    print("  cell <x> <y>          - Toggle cell at position (x, y)")
    print("  clear                 - Clear the grid")
    print("  run [gens] [delay]    - Run simulation")
    print("  step                  - Advance one generation")
    print("  display               - Show current grid")
    print("  patterns              - List available patterns")
    print("  quit                  - Exit")
    print()
    
    game = GameOfLife(width=40, height=25)
    
    while True:
        try:
            command = input("game> ").strip().split()
            if not command:
                continue
                
            cmd = command[0].lower()
            
            if cmd == 'quit':
                break
            elif cmd == 'display':
                game.display()
            elif cmd == 'clear':
                game.clear()
                print("Grid cleared.")
            elif cmd == 'step':
                game.next_generation()
                game.display()
            elif cmd == 'patterns':
                patterns = ['glider', 'blinker', 'block', 'beehive', 'toad', 'beacon', 'lwss', 'gun']
                print("Available patterns:", ', '.join(patterns))
            elif cmd == 'pattern' and len(command) >= 4:
                pattern_name = command[1]
                try:
                    x, y = int(command[2]), int(command[3])
                    Patterns.add_pattern_to_game(game, pattern_name, x, y)
                    print(f"Added {pattern_name} at ({x}, {y})")
                    game.display()
                except (ValueError, IndexError) as e:
                    print(f"Error: {e}")
            elif cmd == 'cell' and len(command) >= 3:
                try:
                    x, y = int(command[1]), int(command[2])
                    current_state = game.grid[y, x] if 0 <= y < game.height and 0 <= x < game.width else 0
                    game.set_cell(x, y, 1 - current_state)
                    print(f"Toggled cell at ({x}, {y})")
                    game.display()
                except (ValueError, IndexError) as e:
                    print(f"Error: {e}")
            elif cmd == 'run':
                generations = int(command[1]) if len(command) > 1 else 50
                delay = float(command[2]) if len(command) > 2 else 0.1
                try:
                    game.run_simulation(generations=generations, delay=delay)
                except KeyboardInterrupt:
                    print("\nSimulation stopped.")
            else:
                print("Unknown command. Type 'quit' to exit.")
                
        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"Error: {e}")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description='Conway\'s Game of Life')
    parser.add_argument('--demo', action='store_true',
                      help='Run pattern demonstrations')
    parser.add_argument('--interactive', action='store_true',
                      help='Start in interactive mode')
    parser.add_argument('--pattern', type=str,
                      help='Run a specific pattern')
    parser.add_argument('--width', type=int, default=50,
                      help='Grid width (default: 50)')
    parser.add_argument('--height', type=int, default=30,
                      help='Grid height (default: 30)')
    parser.add_argument('--generations', type=int, default=100,
                      help='Number of generations to run (default: 100)')
    parser.add_argument('--delay', type=float, default=0.1,
                      help='Delay between generations in seconds (default: 0.1)')
    
    args = parser.parse_args()
    
    if args.demo:
        demo_patterns()
    elif args.interactive:
        interactive_mode()
    elif args.pattern:
        game = GameOfLife(width=args.width, height=args.height)
        try:
            Patterns.add_pattern_to_game(game, args.pattern, 10, 10)
            game.run_simulation(generations=args.generations, delay=args.delay)
        except ValueError as e:
            print(f"Error: {e}")
        except KeyboardInterrupt:
            print("\nSimulation stopped.")
    else:
        # Default behavior: show help and start interactive mode
        parser.print_help()
        print("\nStarting interactive mode...")
        interactive_mode()


if __name__ == '__main__':
    main()