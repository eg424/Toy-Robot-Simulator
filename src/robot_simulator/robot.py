
class Robot:
    """Represents a toy robot operating on a tabletop."""
    
    DIRECTIONS = ['NORTH', 'EAST', 'SOUTH', 'WEST']
    
    def __init__(self, table):
        self.x = None
        self.y = None
        self.direction = None
        self.table = table
        self.is_placed = False
    
    def place(self, x, y, direction):
        """Place the robot if the position and direction are valid."""

        if self.table.is_valid_position(x, y) and direction in self.DIRECTIONS:
            self.x = x
            self.y = y
            self.direction = direction
            self.is_placed = True
           
            return f"Robot placed at ({self.x}, {self.y}) facing {self.direction}."
        
        return "Invalid position. Robot not placed on the table."
                  
    def move(self):
        """Move the robot one unit forward."""
        
        if not self.is_placed:
            return "Robot is not placed on the table."
        
        new_x, new_y = self.x, self.y
        
        if self.direction == 'NORTH':
            new_y += 1
        elif self.direction == 'SOUTH':
            new_y -= 1
        elif self.direction == 'EAST':
            new_x += 1
        elif self.direction == 'WEST':
            new_x -= 1
            
        # Validate new position before updating
        if self.table.is_valid_position(new_x, new_y):
            self.x, self.y = new_x, new_y
            return f"Robot moved to ({self.x}, {self.y}) facing {self.direction}."
        else:
            return "Move ignored to prevent falling off the table."
                   
    def turn_left(self):
        """Rotate the robot 90 degrees anticlockwise."""

        if not self.is_placed:
            return "Robot is not placed on the table."
        
        # Find current index and update robot's direction
        current_ix = self.DIRECTIONS.index(self.direction)
        new_ix = (current_ix - 1) % len(self.DIRECTIONS)
        
        self.direction = self.DIRECTIONS[new_ix]
        
        return f"Robot turned left. Now facing {self.direction}."    
    
    def turn_right(self):
        """Rotate the robot 90 degrees clockwise."""
        
        if not self.is_placed:
            return "Robot is not placed on the table."
        
        # Find current index and update robot's direction
        current_ix = self.DIRECTIONS.index(self.direction)
        new_ix = (current_ix + 1) % len(self.DIRECTIONS)
        self.direction = self.DIRECTIONS[new_ix]
        
        return f"Robot turned right. Now facing {self.direction}."
    
    def report(self): 
        """Return the robot's current position and direction."""

        if not self.is_placed:
            return "Robot is not placed on the table."

        return f"{self.x},{self.y},{self.direction}"