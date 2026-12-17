import pytest

from robot_simulator.robot import Robot
from robot_simulator.simulator import Simulator
from robot_simulator.table import Table


@pytest.fixture
def simulator():
    return Simulator(Robot(Table()))


def run(simulator, commands):
    """Run commands and return the output of the last one."""
    result = None
    for command in commands:
        result = simulator.process_command(command)
    return result


# Examples from the task

@pytest.mark.parametrize("commands, expected", [
    (["PLACE 0,0,NORTH", "MOVE", "REPORT"], "0,1,NORTH"),
    (["PLACE 0,0,NORTH", "LEFT", "REPORT"], "0,0,WEST"),
    (["PLACE 1,2,EAST", "MOVE", "MOVE", "LEFT", "MOVE", "REPORT"], "3,3,NORTH"),
])
def test_task_examples(simulator, commands, expected):
    assert run(simulator, commands) == expected


# Turning

@pytest.mark.parametrize("command, expected", [
    ("LEFT", "2,2,WEST"),
    ("RIGHT", "2,2,EAST"),
])
def test_turn_commands(simulator, command, expected):
    run(simulator, ["PLACE 2,2,NORTH", command])

    assert simulator.process_command("REPORT") == expected


# Commands before a valid PLACE are discarded

@pytest.mark.parametrize("command", ["MOVE", "LEFT", "RIGHT", "REPORT"])
def test_commands_before_place_are_ignored(simulator, command):
    simulator.process_command(command)

    assert simulator.robot.is_placed is False


def test_invalid_place_does_not_start_the_robot(simulator):
    run(simulator, ["PLACE 5,5,NORTH", "MOVE"])

    assert simulator.robot.is_placed is False


def test_commands_work_after_first_valid_place(simulator):
    run(simulator, ["MOVE", "LEFT", "PLACE 2,3,NORTH"])

    assert simulator.process_command("REPORT") == "2,3,NORTH"


# PLACE

def test_place_can_be_repeated(simulator):
    run(simulator, ["PLACE 0,0,NORTH", "PLACE 4,4,SOUTH"])

    assert simulator.process_command("REPORT") == "4,4,SOUTH"


@pytest.mark.parametrize("command", [
    "PLACE",
    "PLACE 1,2",
    "PLACE 1,2,NORTH,EXTRA",
    "PLACE 1, 2, NORTH",
    "PLACE A,2,NORTH",
    "PLACE 5,2,NORTH",
    "PLACE 1,2,UP",
])
def test_malformed_or_invalid_place_is_ignored(simulator, command):
    simulator.process_command("PLACE 3,3,EAST")
    simulator.process_command(command)

    assert simulator.process_command("REPORT") == "3,3,EAST"


# Falling and recovery

def test_move_off_table_is_ignored_and_later_commands_still_work(simulator):
    commands = ["PLACE 0,0,SOUTH", "MOVE", "LEFT", "MOVE", "REPORT"]

    assert run(simulator, commands) == "1,0,EAST"


# Invalid input

@pytest.mark.parametrize("command", ["", "   ", "JUMP"])
def test_empty_or_unknown_command_is_ignored(simulator, command):
    simulator.process_command("PLACE 2,2,NORTH")
    simulator.process_command(command)

    assert simulator.process_command("REPORT") == "2,2,NORTH"