
import sys

from src.robot_simulator.table import Table
from src.robot_simulator.robot import Robot
from src.robot_simulator.simulator import Simulator


def display_help():
    """Display available simulator commands."""

    print("\nAvailable commands:")
    print("  PLACE X,Y,F  - Place the robot on the table")
    print("  MOVE         - Move one unit forward")
    print("  LEFT         - Turn 90 degrees left")
    print("  RIGHT        - Turn 90 degrees right")
    print("  REPORT       - Display current position")
    print("  HELP         - Display available commands")
    print("  EXIT         - Exit the simulator\n")


def display_status(robot):
    """Display the current robot status."""

    if not robot.is_placed:
        print("  Status: Not placed on the table.\n")
        return

    arrows = {
        "NORTH": "^",
        "EAST": ">",
        "SOUTH": "v",
        "WEST": "<"
    }

    print(f"  Position:  ({robot.x}, {robot.y})")
    print(f"  Direction: {robot.direction} {arrows[robot.direction]}")
    print("  Status:    Placed on table\n")


def execute_command(simulator, command):
    """Process and display the result of a command."""

    command = command.strip()

    if not command:
        return True

    action = command.split()[0].upper()

    if action == "EXIT":
        return False

    if action == "HELP":
        display_help()
        return True

    result = simulator.process_command(command)

    print(f"\n{result}")

    if simulator.robot.is_placed and action in (
        "PLACE", "MOVE", "LEFT", "RIGHT"
    ):
        display_status(simulator.robot)

    return True


def run_commands(simulator, commands):
    """Process a sequence of commands."""

    for command in commands:
        if not execute_command(simulator, command):
            break


def main():
    """Run the toy robot simulator."""

    table = Table()
    robot = Robot(table)
    simulator = Simulator(robot)

    print("\n" + "=" * 45)
    print("          TOY ROBOT SIMULATOR")
    print("=" * 45)

    print("\nWelcome to the Toy Robot Simulator!")
    print(f"Table dimensions: {table.width} x {table.height}")
    print("Robot must be placed before movement.")
    print("\nType HELP for available commands.")
    print("Type EXIT to close the simulator.\n")

    # File input
    if len(sys.argv) > 1:

        filename = sys.argv[1]

        try:
            with open(filename, "r", encoding="utf-8") as file:
                run_commands(simulator, file)

        except FileNotFoundError:
            print(f"Error: File not found: {filename}")

        except OSError as error:
            print(f"Error reading file: {error}")

    # Standard input
    else:

        interactive = getattr(sys.stdin, "isatty", lambda: False)()

        if interactive:
            print("Enter commands below.")
            print("Press Ctrl+Z followed by Enter to finish.\n")

            while True:
                try:
                    command = input("robot@simulator > ")

                    if not execute_command(simulator, command):
                        break

                except EOFError:
                    break

                except KeyboardInterrupt:
                    print("\n\nSimulator interrupted.")
                    break

        else:
            # Supports redirected input and automated tests.
            run_commands(simulator, sys.stdin)

    print("\nSimulator terminated.")
    print("=" * 45)


if __name__ == "__main__":
    main()