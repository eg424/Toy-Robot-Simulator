import pytest

from robot_simulator.robot import Robot
from robot_simulator.table import Table

NOT_PLACED = "Robot is not placed on the table."


@pytest.fixture
def robot():
    return Robot(Table())


# Placement

@pytest.mark.parametrize("x, y, direction", [
    (0, 0, "NORTH"),
    (4, 4, "SOUTH"),
    (2, 3, "EAST"),
    (1, 1, "WEST"),
])
def test_valid_place(robot, x, y, direction):
    robot.place(x, y, direction)

    assert robot.report() == f"{x},{y},{direction}"


@pytest.mark.parametrize("x, y, direction", [
    (-1, 0, "NORTH"),
    (0, -1, "NORTH"),
    (5, 0, "NORTH"),
    (0, 5, "NORTH"),
    (2, 2, "UP"),
])
def test_invalid_place_is_ignored(robot, x, y, direction):
    robot.place(x, y, direction)

    assert robot.is_placed is False


def test_invalid_place_keeps_previous_position(robot):
    robot.place(2, 3, "NORTH")
    robot.place(9, 9, "EAST")

    assert robot.report() == "2,3,NORTH"


def test_robot_can_be_placed_again(robot):
    robot.place(1, 1, "NORTH")
    robot.place(3, 4, "WEST")

    assert robot.report() == "3,4,WEST"


# Movement

@pytest.mark.parametrize("direction, expected", [
    ("NORTH", "2,3,NORTH"),
    ("SOUTH", "2,1,SOUTH"),
    ("EAST", "3,2,EAST"),
    ("WEST", "1,2,WEST"),
])
def test_move_one_unit_forward(robot, direction, expected):
    robot.place(2, 2, direction)
    robot.move()

    assert robot.report() == expected


@pytest.mark.parametrize("x, y, direction", [
    (2, 4, "NORTH"),
    (2, 0, "SOUTH"),
    (4, 2, "EAST"),
    (0, 2, "WEST"),
])
def test_move_off_table_is_ignored(robot, x, y, direction):
    robot.place(x, y, direction)
    robot.move()

    assert robot.report() == f"{x},{y},{direction}"


def test_robot_can_move_after_an_ignored_move(robot):
    robot.place(4, 2, "EAST")
    robot.move()  # ignored, would fall
    robot.turn_left()
    robot.move()

    assert robot.report() == "4,3,NORTH"


# Rotation

@pytest.mark.parametrize("start, expected", [
    ("NORTH", "WEST"),
    ("WEST", "SOUTH"),
    ("SOUTH", "EAST"),
    ("EAST", "NORTH"),
])
def test_turn_left(robot, start, expected):
    robot.place(2, 2, start)
    robot.turn_left()

    assert robot.report() == f"2,2,{expected}"


@pytest.mark.parametrize("start, expected", [
    ("NORTH", "EAST"),
    ("EAST", "SOUTH"),
    ("SOUTH", "WEST"),
    ("WEST", "NORTH"),
])
def test_turn_right(robot, start, expected):
    robot.place(2, 2, start)
    robot.turn_right()

    assert robot.report() == f"2,2,{expected}"


# Robot not on the table

@pytest.mark.parametrize("action", ["move", "turn_left", "turn_right", "report"])
def test_commands_ignored_when_not_placed(robot, action):
    assert getattr(robot, action)() == NOT_PLACED
    assert robot.is_placed is False