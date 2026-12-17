
class Table:
    """Represents the tabletop and validates robot positions."""

    def __init__(self, width=5, height=5):
        self.width = width
        self.height = height

    def is_valid_position(self, x, y):
        return 0 <= x < self.width and 0 <= y < self.height