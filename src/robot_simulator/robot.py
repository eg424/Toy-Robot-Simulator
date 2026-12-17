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
    # Initialise variables
    def __init__(self):
        self.x = None
        self.y = None
        self.direction = None
        self.table = table.Table()
    
    # Place X,Y,F    
    def place(self, x, y, F):
        if self.table.is_valid_position(x, y):
            self.x = x
            self.y = y
            self.direction = F
            print(f"Robot placed at ({self.x}, {self.y}) facing {self.direction}.")
        else:
            print("Invalid position. Robot not placed on the table.")
            self.x = None
            self.y = None
            self.direction = None
            
    # Report X,Y,F    
    def report(self):
        if self.x is not None and self.y is not None and self.direction is not None:
            print(f"{self.x},{self.y},{self.direction}")
        else:
            print("Robot is not placed on the table.")
        
# if __name__ == "__main__":
#     robot = Robot() 
#     robot.place(0, 0, "NORTH")
#     robot.report()