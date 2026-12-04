import pytest

from aoc import day03
from aoc.day03 import Point

samples_part1 = [
    (
        """#...#
        .....
        .....
        .....
        #...#
        """,
        1,
    ),
    (
        """.#..#
        .....
        .....
        .#..#
        .....
        """,
        1,
    ),
    (
        """.....
        .....
        .##..
        .##..
        .....
        """,
        1,
    ),
    (
        """#.###
        .##.#
        ##.##
        .#.#.
        .##.#
        """,
        1,
    ),
]

samples_part2 = [
    (
        """#...#
        .....
        .....
        .....
        #...#
        """,
        1,
    ),
    (
        """.#...
        ....#
        .....
        #....
        ...#.
        """,
        1,
    ),
    (
        """..#..
        .....
        #...#
        .....
        ..#..
        """,
        1,
    ),
    (
        """....#..
        .......
        #......
        .......
        ......#
        .......
        ..#....
        """,
        1,
    ),
    (
        """#..#..#
        .......
        .......
        #..#..#
        .......
        .......
        #..#..#
        """,
        6,
    ),
    (
        """..#....
        ....#..
        .#....#
        ...#...
        #....#.
        ..#....
        ....#..
        """,
        6,
    ),
    (
        """#.###
        .##.#
        ##.##
        .#.#.
        .##.#
        """,
        5,
    ),
    (
        """#######
        #######
        #######
        #######
        #######
        #######
        #######
        """,
        196,
    ),
]


@pytest.mark.parametrize("input,expected", samples_part1)
def test_squares(input, expected):
    map = day03.preprocess(input.split())
    assert map.count_squares() == expected


@pytest.mark.parametrize("input,expected", samples_part2)
def test_rotating_squares(input, expected):
    map = day03.preprocess(input.split())
    print(map.trees)
    assert map.count_rotated_squares() == expected


def test_rotate_left() -> None:
    assert Point(0, 0).rotate_right(Point(1, 4)) == Point(4, -1)
    assert Point(1, 4).rotate_right(Point(0, 0)) == Point(-3, 5)
