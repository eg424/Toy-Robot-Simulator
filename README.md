
# Toy Robot Simulator

A Python-based Toy Robot Simulator developed for the Mars Rover Technical Test.

The application simulates a robot moving across a 5 × 5 tabletop. The robot can be placed, moved and rotated using simple commands. Movement that would cause the robot to fall off the table is prevented.

## Features

- 5 × 5 tabletop with configurable dimensions.
- Place the robot at any valid coordinate and orientation.
- Move the robot one unit forward in its current direction.
- Rotate the robot 90 degrees left or right.
- Prevent movement beyond the table boundaries.
- Ignore commands until a valid placement has been made.
- Support repeated placement commands.
- Accept commands from standard input or a text file.
- Interactive command-line interface with HELP and EXIT commands.
- Automated test suite using pytest.

## Project Structure

```text
toy-robot-simulator/
│
├── src/
│   └── robot_simulator/
│       ├── __init__.py
│       ├── robot.py
│       ├── table.py
│       ├── simulator.py
│       └── cli.py
│
├── tests/
│   ├── test_robot.py
│   ├── test_table.py
│   ├── test_simulator.py
│   └── test_cli.py
│
├── examples/
│   ├── example_a.txt
│   ├── example_b.txt
│   ├── example_c.txt
│   └── example_d.txt
│
├── README.md
├── pyproject.toml
└── .gitignore
```

## Requirements

- Python 3.10 or later
- pytest (for running tests)
- pytest-cov (for generating coverage reports)

No third-party dependencies are required to run the simulator itself.

## Installation

Clone the repository:

```bash
git clone https://github.com/eg424/Toy-Robot-Simulator.git
cd Toy-Robot-Simulator
```

Install the project and development dependencies:

```bash
pip install -e ".[dev]"
```

This installs the project in editable mode along with the testing dependencies.

## Running the Simulator

The simulator supports interactive input and command files.

### Interactive Mode

Run the application:

```bash
python -m robot_simulator.cli
```

Enter commands directly into the terminal. In this mode the simulator gives
feedback after every command, including the robot's position and direction.

### Available Commands

| Command | Description |
|---|---|
| `PLACE X,Y,F` | Place the robot at coordinates X,Y facing direction F |
| `MOVE` | Move one unit forward |
| `LEFT` | Rotate 90 degrees anticlockwise |
| `RIGHT` | Rotate 90 degrees clockwise |
| `REPORT` | Display the robot's current position and direction |
| `HELP` | Display available commands |
| `EXIT` | Exit the simulator |

Valid directions are `NORTH`, `SOUTH`, `EAST` and `WEST`.

### Running from a File

The simulator also accepts a text file containing a sequence of commands.

Example file: `examples/example_a.txt`

```text
PLACE 0,0,NORTH
MOVE
REPORT
```

Run the simulator:

```bash
python -m robot_simulator.cli examples/example_a.txt
```

Output:

```text
0,1,NORTH
```

When commands come from a file or standard input, only the output of `REPORT`
is printed. Commands that are ignored (for example before the robot is placed,
or a move that would fall off the table) produce no output. Errors, such as a
missing file, are written to standard error and the exit code is 1.

### Standard Input

The simulator also supports redirected standard input:

```bash
python -m robot_simulator.cli < examples/example_a.txt
```

## Example

Input:

```text
PLACE 1,2,EAST
MOVE
MOVE
LEFT
MOVE
REPORT
```

Output:

```text
3,3,NORTH
```

### Example Files

| File | Expected output |
|---|---|
| `examples/example_a.txt` | `0,1,NORTH` |
| `examples/example_b.txt` | `0,0,WEST` |
| `examples/example_c.txt` | `3,3,NORTH` |
| `examples/example_d.txt` | `1,2,EAST` |

## Simulator Rules

- The tabletop uses coordinates from `(0,0)` to `(4,4)`.
- The origin `(0,0)` represents the south-west corner.
- The robot must be successfully placed before other commands are accepted.
- Invalid placements are ignored without changing the robot's existing position.
- A movement that would take the robot outside the tabletop is ignored.
- The robot can continue receiving valid commands after an invalid movement.
- Rotation changes the robot's direction without changing its position.
- Commands are case-insensitive.

## Running Tests

The project uses pytest for automated testing.

Run all tests with:

```bash
python -m pytest
```

Run tests with a coverage summary:

```bash
python -m pytest --cov=src --cov-report=term-missing
```

Generate an HTML coverage report:

```bash
python -m pytest --cov=src --cov-report=html
```

Optionally, open the report in a browser to view the results:

```bash
start htmlcov/index.html
```

### Test Coverage

The automated test suite contains 79 tests covering:

- Robot placement and validation.
- Movement in all four directions.
- Table boundary protection.
- Left and right rotation.
- Commands issued before placement.
- Invalid and malformed commands.
- Repeated robot placement.
- Simulator command processing.
- Interactive CLI behaviour.
- File and standard input handling.
- CLI error handling.
- The example files in `examples/`.

**Current statement coverage: 100% (178 statements).**

## Design

The application is organised into separate modules to keep responsibilities clear and make the code easier to maintain and test.

| Module | Responsibility |
|---|---|
| `robot.py` | Manages robot position, direction, movement and rotation. |
| `table.py` | Represents the tabletop and validates coordinates. |
| `simulator.py` | Parses and processes commands, coordinating interactions with the robot. |
| `cli.py` | Handles user interaction, input sources and terminal output. |

The implementation uses a simple object-oriented approach, with each component responsible for a specific part of the simulation.

The design also emphasises input validation, separation of responsibilities and boundary checking to ensure the robot operates within the defined tabletop.