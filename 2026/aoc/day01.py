from aoc.core import load_data, print_solution

type RawData = list[int]
type Data = list[tuple[int, int]]
type Solution = int


def preprocess(data: RawData) -> Data:
    counts = {}
    for each in data:
        counts[each] = counts.get(each, 0) + 1

    return sorted(counts.items(), key=lambda e: e[1], reverse=True)


def multiply_top(counts: Data, n: int) -> int:

    assert n > 0

    total = 1
    for value, _ in counts[:n]:
        total *= value

    return total


def part_1(sorted_counts: Data) -> int:
    return multiply_top(sorted_counts, 3)


def part_2(sorted_counts: Data) -> Solution:
    return multiply_top(list(reversed(sorted_counts)), 3)


if __name__ == "__main__":
    data = load_data(day=1, parse_numbers=True)
    data = preprocess(data)
    print_solution(part_1(data), part_2(data))
