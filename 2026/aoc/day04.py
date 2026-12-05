from aoc.core import load_data, print_solution

type RawData = list[str]
type Data = list[str]
type Solution = int


def find_minimum_pattern(code: str) -> int:
    for length in range(1, len(code)):
        if has_pattern_of_lenght(code, length):
            return length
    return len(code)


def has_pattern_of_lenght(code: str, length: int) -> bool:
    for position in range(length):
        if not check_position_for_pattern_of_length(code, position, length):
            return False
    return True


def check_position_for_pattern_of_length(code: str, position: int, length: int) -> bool:
    possible_characters = {code[i] for i in range(position, len(code), length)}
    possible_characters.discard("?")
    return len(possible_characters) <= 1


def preprocess(data: RawData) -> Data:
    return data


def part_1(data: Data) -> int:
    return sum(find_minimum_pattern(each) for each in data)


def part_2(data: Data) -> Solution:
    long_barcode = "".join(data)
    return find_minimum_pattern(long_barcode)


if __name__ == "__main__":
    data = load_data(day=4, parse_numbers=False)
    data = preprocess(data)
    print_solution(part_1(data), part_2(data))
