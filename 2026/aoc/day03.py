from collections.abc import Iterable
from dataclasses import dataclass
from typing import Self

from aoc.core import load_data, print_solution

type RawData = Iterable[str]
type Data = Map
type Solution = int


@dataclass(frozen=True)
class Point:
    x: int
    y: int

    def __add__(self, other: Point) -> Self:
        return self.__class__(self.x + other.x, self.y + other.y)

    def rotate_right(self, other: Point) -> Self:
        """Return the other point rotated by 90° using self as the center of rotation.

        Example:
            (1, 4) rotated with center (0, 0) -> (4, -1)
        """
        dx = other.x - self.x
        dy = other.y - self.y
        return self.__class__(self.x + dy, self.y - dx)


class Map:
    def __init__(self, size: int, trees: set[Point]) -> None:
        self.size = size
        self.trees = trees

    def __len__(self) -> int:
        return self.size

    def __str__(self) -> str:
        return f"Map(size={self.size},trees={self.trees})"

    def parse(map: Iterable[str]) -> Map:
        """Parse the map into a set of points where a tree is"""
        data = list(map)
        return Map(
            size=len(data),
            trees={
                Point(x, y)
                for y, row in enumerate(data)
                for x, each in enumerate(row)
                if each == "#"
            },
        )

    def has_square_of_size(self, size: int, position: Point) -> bool:
        assert size > 0
        for each in [Point(0, 0), Point(size, 0), Point(0, size), Point(size, size)]:
            if position + each not in self.trees:
                return False
        return True

    def count_squares_from_position(self, position: Point) -> int:
        max_square_size = min(self.size - position.x, self.size - position.y)

        return sum(
            1
            for size in range(1, max_square_size)
            if self.has_square_of_size(size, position)
        )

    def count_squares(self) -> int:
        return sum(
            self.count_squares_from_position(position) for position in self.trees
        )

    def has_rotated_square_including_segment(self, first: Point, second: Point) -> bool:
        """Checks if first and second are part of a rotated square.

        Only consider the case where left and right are the first two points
        in a square that continues rotating towards right.
        Other cases are considered when iterating through the other trees in the map.
        Examples:
        ----      -----
        |2.|  or  |2..|
        |1.|      |...|
        ----      |1..|
                  -----
        """

        third = first.rotate_right(second)
        fourth = third.rotate_right(first)

        return third in self.trees and fourth in self.trees

    def count_rotated_squares(self) -> int:
        # we visit the trees from top to bottom, left to right
        tree_queue = sorted(self.trees, key=lambda p: (p.y, p.x), reverse=True)
        rotated_squares = 0

        while tree_queue:
            tree = tree_queue.pop()

            for other_tree in tree_queue:
                if (
                    # we only consider trees that are in the same line or below and to
                    # the right of the current tree, so we do not count squares twice
                    (tree.y <= other_tree.y)
                    and (tree.x < other_tree.x)
                    and self.has_rotated_square_including_segment(tree, other_tree)
                ):
                    rotated_squares += 1

        return rotated_squares


def preprocess(data: RawData) -> Data:
    return Map.parse(data)


def part_1(data: Data) -> int:
    return data.count_squares()


def part_2(data: Data) -> Solution:
    return data.count_rotated_squares()


if __name__ == "__main__":
    data = load_data(day=3, parse_numbers=False)
    data = preprocess(data)
    print_solution(part_1(data), part_2(data))
