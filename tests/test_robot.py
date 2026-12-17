
import pytest

from src.robot_simulator.robot import Robot


@pytest.fixture
def robot():
    """Create a fresh robot for each test."""
    return Robot()


# TEST 1: Turn left from NORTH
def test_turn_left(robot):
    robot.place(0, 0, "NORTH")
    robot.turn_left()

    assert robot.direction == "WEST"


# TEST 2: Turn right from NORTH
def test_turn_right(robot):
    robot.place(0, 0, "NORTH")
    robot.turn_right()

    assert robot.direction == "EAST"


# TEST 3: Complete rotation right
def test_four_right_turns(robot):
    robot.place(0, 0, "NORTH")

    for _ in range(4):
        robot.turn_right()

    assert robot.direction == "NORTH"


# TEST 4: Complete rotation left
def test_four_left_turns(robot):
    robot.place(0, 0, "NORTH")

    for _ in range(4):
        robot.turn_left()

    assert robot.direction == "NORTH"


# TEST 5: Turn left before placement
def test_turn_before_placement(robot):
    result = robot.turn_left()

    assert result == "Robot is not placed on the table."