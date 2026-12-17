
class Simulator:
    """Processes commands and controls the robot simulator."""

    def __init__(self, robot):
        self.robot = robot

    def process_command(self, command):
        """Validate and execute a simulator command."""
        
        parts = command.split()

        if not parts:
            return "No command provided."

        action = parts[0].upper()

        # Ignore all commands except PLACE until the robot is placed.
        if not self.robot.is_placed and action != "PLACE":
            return "Robot is not placed on the table."

        if action == "PLACE":

            if len(parts) != 2:
                return "Invalid PLACE command format. Use PLACE X,Y,F."

            position = parts[1].split(',')

            # Keep split because avoids accessing parts[1] if it doesn't exist
            if len(position) != 3:
                return "Invalid PLACE command format. Use PLACE X,Y,F."

            try:
                x = int(position[0])
                y = int(position[1])
                direction = position[2].upper()

                return self.robot.place(x, y, direction)

            except ValueError:
                return "Invalid PLACE command. X and Y must be integers."

        elif action == "MOVE":
            return self.robot.move()

        elif action == "LEFT":
            return self.robot.turn_left()

        elif action == "RIGHT":
            return self.robot.turn_right()

        elif action == "REPORT":
            return self.robot.report()

        return "Unknown command."