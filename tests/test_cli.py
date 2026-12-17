import io
import runpy

import pytest

import robot_simulator.cli as cli
from robot_simulator.cli import display_status, main
from robot_simulator.robot import Robot
from robot_simulator.table import Table


def run_cli(monkeypatch, capsys, commands, from_file_in=None):
    """Run main() with commands from a file (if tmp_path given) or stdin."""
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


# Input sources

def test_commands_from_file(monkeypatch, capsys, tmp_path):
    out = run_cli(monkeypatch, capsys,
                  ["PLACE 0,0,NORTH", "MOVE", "REPORT"], tmp_path)

    assert "0,1,NORTH" in out


def test_commands_from_stdin(monkeypatch, capsys):
    out = run_cli(monkeypatch, capsys,
                  ["PLACE 1,2,EAST", "MOVE", "MOVE", "LEFT", "MOVE", "REPORT"])

    assert "3,3,NORTH" in out


def test_missing_file(monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["toy-robot", "missing.txt"])
    main()

    assert "file not found" in capsys.readouterr().out.lower()


def test_unreadable_file(monkeypatch, capsys, tmp_path):
    monkeypatch.setattr("sys.argv", ["toy-robot", str(tmp_path)])  # a directory
    main()

    assert "error reading file" in capsys.readouterr().out.lower()


# Interactive session

def test_interactive_session(monkeypatch, capsys):
    lines = iter(["PLACE 0,0,NORTH", "MOVE", "REPORT", "HELP", "", "EXIT", "MOVE"])
    stdin = io.StringIO()
    stdin.isatty = lambda: True
    monkeypatch.setattr("sys.argv", ["toy-robot"])
    monkeypatch.setattr("sys.stdin", stdin)
    monkeypatch.setattr("builtins.input", lambda prompt="": next(lines))

    main()
    out = capsys.readouterr().out

    assert "0,1,NORTH" in out
    assert "Available commands" in out
    assert "Simulator terminated." in out


@pytest.mark.parametrize("error", [EOFError, KeyboardInterrupt])
def test_interactive_session_ends_on_eof_or_ctrl_c(monkeypatch, capsys, error):
    def raise_error(prompt=""):
        raise error

    stdin = io.StringIO()
    stdin.isatty = lambda: True
    monkeypatch.setattr("sys.argv", ["toy-robot"])
    monkeypatch.setattr("sys.stdin", stdin)
    monkeypatch.setattr("builtins.input", raise_error)

    main()

    assert "Simulator terminated." in capsys.readouterr().out


# Special commands and output

def test_exit_stops_processing(monkeypatch, capsys, tmp_path):
    out = run_cli(monkeypatch, capsys,
                  ["PLACE 0,0,NORTH", "EXIT", "MOVE", "REPORT"], tmp_path)

    assert "0,1,NORTH" not in out
    assert "Simulator terminated." in out


def test_help_lists_commands(monkeypatch, capsys):
    out = run_cli(monkeypatch, capsys, ["HELP"])

    for command in ("PLACE X,Y,F", "MOVE", "LEFT", "RIGHT", "REPORT"):
        assert command in out


def test_status_shown_after_movement_commands(monkeypatch, capsys):
    out = run_cli(monkeypatch, capsys, ["PLACE 2,3,NORTH"])

    assert "Position:  (2, 3)" in out
    assert "Direction: NORTH ^" in out


def test_status_when_robot_not_placed(capsys):
    display_status(Robot(Table()))

    assert "Not placed" in capsys.readouterr().out


def test_runs_as_module(monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["robot_simulator.cli"])
    monkeypatch.setattr(
        "sys.stdin",
        io.StringIO("PLACE 0,0,NORTH\nREPORT\n")
    )

    runpy.run_module(
        "robot_simulator.cli",
        run_name="__main__"
    )

    assert "0,0,NORTH" in capsys.readouterr().out