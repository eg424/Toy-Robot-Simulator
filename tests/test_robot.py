import pytest

from src.robot_simulator import Robot, Table


@pytest.fixture
def robot():
    return Robot(Table())


# Initial state

def test_robot_initial_state(robot):
    assert robot.x is None
    assert robot.y is None
    assert robot.direction is None
    assert robot.is_placed is False


def test_robot_initial_report(robot):
    assert robot.report() == (
        "Robot is not placed on the table."
    )


# Placement

@pytest.mark.parametrize("x, y, direction", [
    (0, 0, "NORTH"),
    (0, 4, "SOUTH"),
    (4, 0, "EAST"),
    (4, 4, "WEST"),
    (2, 3, "NORTH"),
])
def test_valid_robot_placement(robot, x, y, direction):
    robot.place(x, y, direction)

    assert robot.is_placed is True
    assert robot.report() == f"{x},{y},{direction}"


@pytest.mark.parametrize("x, y, direction", [
    (-1, 0, "NORTH"),
    (0, -1, "NORTH"),
    (5, 0, "NORTH"),
    (0, 5, "NORTH"),
    (2, 3, "INVALID"),
])
def test_invalid_robot_placement(robot, x, y, direction):
    robot.place(x, y, direction)

    assert robot.is_placed is False
    assert robot.report() == (
        "Robot is not placed on the table."
    )


def test_invalid_placement_preserves_existing_position(robot):
    robot.place(2, 3, "NORTH")
    robot.place(8, 3, "EAST")

    assert robot.report() == "2,3,NORTH"


def test_robot_can_be_repositioned(robot):
    robot.place(1, 1, "NORTH")
    robot.place(3, 4, "WEST")

    assert robot.report() == "3,4,WEST"


# Movement

@pytest.mark.parametrize("direction, x, y", [
    ("NORTH", 2, 3),
    ("SOUTH", 2, 1),
    ("EAST", 3, 2),
    ("WEST", 1, 2),
])
def test_robot_moves_in_all_directions(
    robot, direction, x, y
):
    robot.place(2, 2, direction)
    robot.move()

    assert robot.report() == f"{x},{y},{direction}"


def test_robot_moves_multiple_times(robot):
    robot.place(0, 0, "NORTH")

    robot.move()
    robot.move()
    robot.move()

    assert robot.report() == "0,3,NORTH"


@pytest.mark.parametrize("x, y, direction", [
    (2, 4, "NORTH"),
    (2, 0, "SOUTH"),
    (4, 2, "EAST"),
    (0, 2, "WEST"),
])
def test_robot_cannot_fall_off_table(
    robot, x, y, direction
):
    robot.place(x, y, direction)
    robot.move()

    assert robot.report() == f"{x},{y},{direction}"


def test_robot_can_move_after_invalid_move(robot):
    robot.place(4, 2, "EAST")

    robot.move()
    robot.turn_left()
    robot.move()

    assert robot.report() == "4,3,NORTH"


def test_multiple_invalid_moves(robot):
    robot.place(4, 4, "NORTH")

    for _ in range(3):
        robot.move()

    assert robot.report() == "4,4,NORTH"


# Rotation

@pytest.mark.parametrize("initial, expected", [
    ("NORTH", "WEST"),
    ("WEST", "SOUTH"),
    ("SOUTH", "EAST"),
    ("EAST", "NORTH"),
])
def test_turn_left(robot, initial, expected):
    robot.place(2, 2, initial)
    robot.turn_left()

    assert robot.report() == f"2,2,{expected}"


@pytest.mark.parametrize("initial, expected", [
    ("NORTH", "EAST"),
    ("EAST", "SOUTH"),
    ("SOUTH", "WEST"),
    ("WEST", "NORTH"),
])
def test_turn_right(robot, initial, expected):
    robot.place(2, 2, initial)
    robot.turn_right()

    assert robot.report() == f"2,2,{expected}"


def test_four_left_turns(robot):
    robot.place(2, 2, "NORTH")

    for _ in range(4):
        robot.turn_left()

    assert robot.report() == "2,2,NORTH"


def test_four_right_turns(robot):
    robot.place(2, 2, "NORTH")

    for _ in range(4):
        robot.turn_right()

    assert robot.report() == "2,2,NORTH"


def test_left_then_right(robot):
    robot.place(2, 2, "NORTH")

    robot.turn_left()
    robot.turn_right()

    assert robot.report() == "2,2,NORTH"


def test_rotation_does_not_change_position(robot):
    robot.place(3, 3, "NORTH")

    robot.turn_left()
    robot.turn_right()

    assert robot.x == 3
    assert robot.y == 3