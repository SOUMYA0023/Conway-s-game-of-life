"""Common patterns for Conway's Game of Life."""


class Patterns:
    """Collection of classic Game of Life patterns."""
    
    @staticmethod
    def glider():
        """Returns a glider pattern."""
        return [
            (1, 0),
            (2, 1),
            (0, 2),
            (1, 2),
            (2, 2)
        ]
    
    @staticmethod
    def blinker():
        """Returns a blinker pattern (period 2 oscillator)."""
        return [
            (1, 0),
            (1, 1),
            (1, 2)
        ]
    
    @staticmethod
    def block():
        """Returns a block pattern (still life)."""
        return [
            (0, 0),
            (0, 1),
            (1, 0),
            (1, 1)
        ]
    
    @staticmethod
    def beehive():
        """Returns a beehive pattern (still life)."""
        return [
            (1, 0),
            (2, 0),
            (0, 1),
            (3, 1),
            (1, 2),
            (2, 2)
        ]
    
    @staticmethod
    def toad():
        """Returns a toad pattern (period 2 oscillator)."""
        return [
            (1, 1),
            (2, 1),
            (3, 1),
            (0, 2),
            (1, 2),
            (2, 2)
        ]
    
    @staticmethod
    def beacon():
        """Returns a beacon pattern (period 2 oscillator)."""
        return [
            (0, 0),
            (1, 0),
            (0, 1),
            (2, 3),
            (3, 2),
            (3, 3)
        ]
    
    @staticmethod
    def lightweight_spaceship():
        """Returns a lightweight spaceship (LWSS) pattern."""
        return [
            (1, 0),
            (4, 0),
            (0, 1),
            (0, 2),
            (4, 2),
            (0, 3),
            (1, 3),
            (2, 3),
            (3, 3)
        ]
    
    @staticmethod
    def gospel_glider_gun():
        """Returns a Gosper glider gun pattern."""
        return [
            (24, 0),
            (22, 1),
            (24, 1),
            (12, 2),
            (13, 2),
            (20, 2),
            (21, 2),
            (34, 2),
            (35, 2),
            (11, 3),
            (15, 3),
            (20, 3),
            (21, 3),
            (34, 3),
            (35, 3),
            (0, 4),
            (1, 4),
            (10, 4),
            (16, 4),
            (20, 4),
            (21, 4),
            (0, 5),
            (1, 5),
            (10, 5),
            (14, 5),
            (16, 5),
            (17, 5),
            (22, 5),
            (24, 5),
            (10, 6),
            (16, 6),
            (24, 6),
            (11, 7),
            (15, 7),
            (12, 8),
            (13, 8)
        ]
    
    @staticmethod
    def get_pattern(name):
        """Get a pattern by name."""
        patterns = {
            'glider': Patterns.glider,
            'blinker': Patterns.blinker,
            'block': Patterns.block,
            'beehive': Patterns.beehive,
            'toad': Patterns.toad,
            'beacon': Patterns.beacon,
            'lwss': Patterns.lightweight_spaceship,
            'gun': Patterns.gospel_glider_gun
        }
        
        if name.lower() in patterns:
            return patterns[name.lower()]()
        else:
            available = ', '.join(patterns.keys())
            raise ValueError(f"Unknown pattern '{name}'. Available patterns: {available}")
    
    @staticmethod
    def add_pattern_to_game(game, pattern_name, start_x=0, start_y=0):
        """Add a pattern to a GameOfLife instance."""
        pattern = Patterns.get_pattern(pattern_name)
        for x, y in pattern:
            game.set_cell(start_x + x, start_y + y)