# Objective: Create an application in Python that will take in commands and output an end state.

# Simulation of a toy robot moving on square tabletop
# Table: 5 x 5 units
# No obstructions on surface
# Free to roam around the surface of the table, but must not fall off.
# Any movement that would result in the robot falling from the table must be prevented, however further valid movement commands must still be allowed.

# The robot can receive the following commands:
# PLACE X,Y,F - Places the robot on the table at position (X,Y) facing direction F (NORTH, EAST, SOUTH, or WEST).
# MOVE - Moves the robot one unit forward in the direction it is currently facing.
# LEFT - Rotates the robot 90 degrees to the left without changing its position.
# RIGHT - Rotates the robot 90 degrees to the right without changing its position.
# REPORT - Announces the X,Y and F of the robot. This can be in any form, but standard output is sufficient.

# The origin (0,0) is the SOUTH WEST corner of the table.
# The first valid command to the robot is a PLACE command, after that, any sequence of commands may be issued, in any order, including another PLACE command.
# The application should discard all commands in the sequence until a valid PLACE command has been executed.
# A robot that is not on the table should ignore the MOVE, LEFT, RIGHT and REPORT commands.
# Input can be from a file or from standard input.
# Provide test data to exercise the application.

import table

class Robot:
    
    DIRECTIONS = ['NORTH', 'EAST', 'SOUTH', 'WEST']
    
    # Initialise variables
    def __init__(self):
        self.x = None
        self.y = None
        self.direction = None
        self.table = table.Table()
        self.is_placed = False
    
    # Place X,Y,F    
    def place(self, x, y, F):
        
        if self.table.is_valid_position(x, y) and F in self.DIRECTIONS:
            self.x = x
            self.y = y
            self.direction = F
            self.is_placed = True
           
            return f"Robot placed at ({self.x}, {self.y}) facing {self.direction}."
        
        else:
            return "Invalid position. Robot not placed on the table."
            
    # Report X,Y,F    
    def report(self):
        if self.x is not None and self.y is not None and self.direction is not None:
            print(f"{self.x},{self.y},{self.direction}")
        else:
            print("Robot is not placed on the table.")
            
    # Move
    def move(self):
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
            
    # Left (90 deg)
    def turn_left(self):
        if not self.is_placed:
            return "Robot is not placed on the table."
        
        # Find current index and update robot's direction
        current_ix = self.DIRECTIONS.index(self.direction)
        new_ix = (current_ix - 1) % len(self.DIRECTIONS)
        self.direction = self.DIRECTIONS[new_ix]
        
        return f"Robot turned left. Now facing {self.direction}."    
    
    # Right
    def turn_right(self):
        if not self.is_placed:
            return "Robot is not placed on the table."
        
        # Find current index and update robot's direction
        current_ix = self.DIRECTIONS.index(self.direction)
        new_ix = (current_ix + 1) % len(self.DIRECTIONS)
        self.direction = self.DIRECTIONS[new_ix]
        
        return f"Robot turned right. Now facing {self.direction}."
            
            
if __name__ == "__main__":
    robot = Robot() 
    #robot.place(0, 0, "NORTH")
    #robot.report()
    #robot.move()
    
    # TEST 1: Turn left from NORTH
    print("\nTEST 1: LEFT")
    print(robot.place(0, 0, "NORTH"))
    print(robot.turn_left())
    robot.report()

    # TEST 2: Turn right from NORTH
    print("\nTEST 2: RIGHT")
    print(robot.place(0, 0, "NORTH"))
    print(robot.turn_right())
    robot.report()

    # TEST 3: Complete rotation right
    print("\nTEST 3: FOUR RIGHT TURNS")
    print(robot.place(0, 0, "NORTH"))
    for _ in range(4):
        print(robot.turn_right())
    robot.report()

    # TEST 4: Complete rotation left
    print("\nTEST 4: FOUR LEFT TURNS")
    print(robot.place(0, 0, "NORTH"))
    for _ in range(4):
        print(robot.turn_left())
    robot.report()

    # TEST 5: Turn left before placement
    print("\nTEST 5: TURN BEFORE PLACEMENT")
    new_robot = Robot()
    print(new_robot.turn_left())