import pytest

from robot_simulator.table import Table


@pytest.mark.parametrize("x, y", [(0, 0), (4, 4), (0, 4), (4, 0), (2, 3)])
def test_positions_on_table_are_valid(x, y):
    assert Table().is_valid_position(x, y) is True


@pytest.mark.parametrize("x, y", [(-1, 0), (0, -1), (5, 0), (0, 5)])
def test_positions_off_table_are_invalid(x, y):
    assert Table().is_valid_position(x, y) is False