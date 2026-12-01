from aoc.core import load_data, print_solution

type RawData = list[str]
type Data = list[str]
type Solution = int


def preprocess(data: RawData) -> Data:
    raise NotImplementedError


def part_1(data: Data) -> int:
    raise NotImplementedError


def part_2(data: Data) -> Solution:
    raise NotImplementedError


if __name__ == "__main__":
    data = load_data(day=0, parse_numbers=False)
    data = preprocess(data)
    print_solution(part_1(data), part_2(data))
