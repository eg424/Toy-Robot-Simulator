import io
import runpy
import sys
from pathlib import Path

import pytest

from robot_simulator.cli import display_status, main
from robot_simulator.robot import Robot
from robot_simulator.table import Table

EXAMPLES = Path(__file__).parent.parent / "examples"


def run_cli(monkeypatch, capsys, commands, from_file_in=None):
    """Run main() with commands from a file (if a folder is given) or stdin."""
    text = "\n".join(commands) + "\n"

    if from_file_in is not None:
        path = from_file_in / "commands.txt"
        path.write_text(text, encoding="utf-8")
        monkeypatch.setattr("sys.argv", ["toy-robot", str(path)])
    else:
        monkeypatch.setattr("sys.argv", ["toy-robot"])
        monkeypatch.setattr("sys.stdin", io.StringIO(text))

    main()
    return capsys.readouterr().out


def start_interactive(monkeypatch, read_input):
    """Make main() run an interactive session using read_input for input."""
    stdin = io.StringIO()
    stdin.isatty = lambda: True
    monkeypatch.setattr("sys.argv", ["toy-robot"])
    monkeypatch.setattr("sys.stdin", stdin)
    monkeypatch.setattr("builtins.input", read_input)


# Input from a file or standard input prints only the REPORT output

def test_commands_from_file(monkeypatch, capsys, tmp_path):
    out = run_cli(monkeypatch, capsys,
                  ["PLACE 0,0,NORTH", "MOVE", "REPORT"], tmp_path)

    assert out == "0,1,NORTH\n"


def test_commands_from_stdin(monkeypatch, capsys):
    out = run_cli(monkeypatch, capsys,
                  ["PLACE 1,2,EAST", "MOVE", "MOVE", "LEFT", "MOVE", "REPORT"])

    assert out == "3,3,NORTH\n"


def test_only_report_output_is_printed(monkeypatch, capsys):
    out = run_cli(monkeypatch, capsys, [
        "REPORT", "MOVE", "PLACE 9,9,NORTH", "HELP", "",
        "PLACE 1,1,EAST", "MOVE", "BOGUS", "REPORT",
    ])

    assert out == "2,1,EAST\n"


def test_exit_stops_processing(monkeypatch, capsys, tmp_path):
    out = run_cli(monkeypatch, capsys,
                  ["PLACE 0,0,NORTH", "EXIT", "REPORT"], tmp_path)

    assert out == ""


@pytest.mark.parametrize("example, expected", [
    ("example_a.txt", "0,1,NORTH"),
    ("example_b.txt", "0,0,WEST"),
    ("example_c.txt", "3,3,NORTH"),
    ("example_d.txt", "1,2,EAST"),
])
def test_example_files(monkeypatch, capsys, example, expected):
    monkeypatch.setattr("sys.argv", ["toy-robot", str(EXAMPLES / example)])

    main()

    assert capsys.readouterr().out == expected + "\n"


# File errors go to stderr and return a failure code

def test_missing_file(monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["toy-robot", "missing.txt"])

    assert main() == 1
    assert "file not found" in capsys.readouterr().err.lower()


def test_unreadable_file(monkeypatch, capsys, tmp_path):
    monkeypatch.setattr("sys.argv", ["toy-robot", str(tmp_path)])  # a directory

    assert main() == 1
    assert "error reading file" in capsys.readouterr().err.lower()


# Interactive session

def test_interactive_session(monkeypatch, capsys):
    lines = iter(["PLACE 2,3,NORTH", "MOVE", "REPORT", "HELP", "", "EXIT", "MOVE"])
    start_interactive(monkeypatch, lambda prompt="": next(lines))

    main()
    out = capsys.readouterr().out

    assert "TOY ROBOT SIMULATOR" in out
    assert "Position:  (2, 4)" in out
    assert "Direction: NORTH ^" in out
    assert "2,4,NORTH" in out
    assert "Available commands" in out
    assert "Simulator terminated." in out


@pytest.mark.parametrize("error", [EOFError, KeyboardInterrupt])
def test_interactive_session_ends_on_eof_or_ctrl_c(monkeypatch, capsys, error):
    def raise_error(prompt=""):
        raise error

    start_interactive(monkeypatch, raise_error)

    main()

    assert "Simulator terminated." in capsys.readouterr().out


def test_status_when_robot_not_placed(capsys):
    display_status(Robot(Table()))

    assert "Not placed" in capsys.readouterr().out


# Running as a script

def test_runs_as_script(monkeypatch, capsys):
    monkeypatch.delitem(sys.modules, "robot_simulator.cli")  # avoid runpy warning
    monkeypatch.setattr("sys.argv", ["robot_simulator.cli"])
    monkeypatch.setattr("sys.stdin", io.StringIO("PLACE 0,0,NORTH\nREPORT\n"))

    with pytest.raises(SystemExit) as exit_info:
        runpy.run_module("robot_simulator.cli", run_name="__main__")

    assert exit_info.value.code == 0
    assert capsys.readouterr().out == "0,0,NORTH\n"