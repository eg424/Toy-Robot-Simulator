
import sys

from .table import Table
from .robot import Robot
from .simulator import Simulator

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


def execute_command(simulator, command, verbose=True):
    """Process and display the result of a command."""

    command = command.strip()

    if not command:
        return True

    action = command.split()[0].upper()

    if action == "EXIT":
        return False

    if action == "HELP":
        if verbose:
            display_help()
        return True

    result = simulator.process_command(command)
    placed = simulator.robot.is_placed

    if verbose:
        print(f"\n{result}")

        if placed and action in ("PLACE", "MOVE", "LEFT", "RIGHT"):
            display_status(simulator.robot)

    elif placed and action == "REPORT":
        print(result)

    return True


def run_commands(simulator, commands, verbose=False):
    """Process a sequence of commands."""

    for command in commands:
        if not execute_command(simulator, command, verbose):
            break


def run_interactive(simulator):
    """Prompt for commands until EXIT, Ctrl+Z or Ctrl+C."""

    table = simulator.robot.table

    print("\n" + "=" * 45)
    print("          TOY ROBOT SIMULATOR")
    print("=" * 45)

    print("\nWelcome to the Toy Robot Simulator!")
    print(f"Table dimensions: {table.width} x {table.height}")
    print("Robot must be placed before movement.")
    print("\nType HELP for available commands.")
    print("Type EXIT to close the simulator.\n")
    print("Enter commands below.")
    print("Press Ctrl+Z followed by Enter to finish.\n")

    while True:
        try:
            command = input("robot@simulator > ")

            if not execute_command(simulator, command, verbose=True):
                break

        except EOFError:
            break

        except KeyboardInterrupt:
            print("\n\nSimulator interrupted.")
            break

    print("\nSimulator terminated.")
    print("=" * 45)


def main():
    """Run the toy robot simulator and return the exit code."""

    simulator = Simulator(Robot(Table()))

    # File input
    if len(sys.argv) > 1:
        filename = sys.argv[1]

        try:
            with open(filename, "r", encoding="utf-8") as file:
                run_commands(simulator, file)

        except FileNotFoundError:
            print(f"Error: File not found: {filename}", file=sys.stderr)
            return 1

        except OSError as error:
            print(f"Error reading file: {error}", file=sys.stderr)
            return 1

    # Interactive terminal
    elif getattr(sys.stdin, "isatty", lambda: False)():
        run_interactive(simulator)

    # Redirected standard input
    else:
        run_commands(simulator, sys.stdin)

    return 0


if __name__ == "__main__":
    sys.exit(main())