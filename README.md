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