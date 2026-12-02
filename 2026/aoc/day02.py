from collections.abc import Iterable

from aoc.core import load_data, print_solution

type RawData = list[str]
type Data = str
type Solution = int


PATTERN = "roygbv"
DISTANCE_TABLE = {each: position for position, each in enumerate(PATTERN)}


def distance(start: str, end: str) -> int:
    start_int = DISTANCE_TABLE[start]
    end_int = DISTANCE_TABLE[end]

    if end_int <= start_int:  # end of the pattern: new round
        end_int += len(DISTANCE_TABLE)

    return end_int - start_int


def path_distance(path: Iterable[str]) -> int:
    current_position = "r"
    total_distance = 0
    for next_instruction in path:
        total_distance += distance(current_position, next_instruction)
        current_position = next_instruction

    return total_distance


def path_counts(path: str) -> dict[str, int]:
    """Count the frequency of the path waypoints.

    Normally one would use a counter from the standard library,
    but implementing it is funnier in this case.
    """
    counts = {}
    for each in path:
        counts[each] = counts.get(each, 0) + 1
    return counts


def maximum_path(path_counts: dict[str, int]) -> Iterable[str]:
    reversed_pattern = list(PATTERN[:1]) + list(reversed(PATTERN[1:]))
    for each in list(reversed_pattern):
        for _ in range(path_counts.get(each, 0)):
            yield each


def preprocess(data: RawData) -> Data:
    return data[0]


def part_1(data: Data) -> int:
    return path_distance(data)


def part_2(data: Data) -> Solution:
    counts = path_counts(data)
    new_path = list(maximum_path(counts))

    return path_distance(new_path)


if __name__ == "__main__":
    data = load_data(day=2, parse_numbers=False)
    data = preprocess(data)
    print_solution(part_1(data), part_2(data))
