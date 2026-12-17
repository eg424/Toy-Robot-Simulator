
class Table:
    # Initialise variables
    def __init__(self, width=5, height=5):
        self.width = width
        self.height = height

    # Validate position
    def is_valid_position(self, x, y): # Inside this class because its a property of the table, not the robot. The robot doesn't know the table, but the table knows about itself.
        return 0 <= x < self.width and 0 <= y < self.height