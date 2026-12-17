import pytest

from src.robot_simulator.table import Table


def test_default_table_dimensions():
    table = Table()

    assert table.width == 5
    assert table.height == 5


def test_custom_table_dimensions():
    table = Table(width=10, height=10)

    assert table.width == 10
    assert table.height == 10


@pytest.mark.parametrize("x, y", [
    (0, 0),
    (4, 4),
    (0, 4),
    (4, 0),
    (2, 3),
])
def test_valid_positions(x, y):
    table = Table()

    assert table.is_valid_position(x, y) is True


@pytest.mark.parametrize("x, y", [
    (-1, 0),
    (0, -1),
    (5, 0),
    (0, 5),
    (5, 5),
    (8, 8),
])
def test_invalid_positions(x, y):
    table = Table()

    assert table.is_valid_position(x, y) is False


def test_custom_table_valid_position():
    table = Table(width=10, height=10)

    assert table.is_valid_position(9, 9) is True


def test_custom_table_invalid_position():
    table = Table(width=10, height=10)

    assert table.is_valid_position(10, 5) is False


@pytest.mark.parametrize("width, height", [
    (0, 5),
    (5, 0),
    (-1, 5),
    (5, -1),
])
def test_invalid_table_dimensions(width, height):
    with pytest.raises(ValueError):
        Table(width, height)