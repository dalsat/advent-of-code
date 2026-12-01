import os
import pathlib
from typing import Literal, overload

import requests
from dotenv import load_dotenv

load_dotenv()


@overload
def load_data(
    day: int, *, split_by: str = "\n", parse_numbers: Literal[True]
) -> list[int]: ...
@overload
def load_data(
    day: int, *, split_by: str = "\n", parse_numbers: Literal[False]
) -> list[str]: ...
def load_data(
    day: int, *, split_by: str = "\n", parse_numbers: bool = False
) -> list[str] | list[int]:

    input_path = pathlib.Path("input")
    input_path.mkdir(exist_ok=True)

    file_path = input_path / f"day{day:02}.txt"

    if not file_path.exists():
        file_path.write_text(download_day(day))

    with open(file_path) as file:
        data = [each.strip() for each in file.read().split(split_by) if each.strip()]

        if parse_numbers:
            data = [int(each) for each in data]

        return data


def print_solution(part_1, part_2) -> None:
    print(f"Part 1: {part_1}")
    print(f"Part 2: {part_2}")


def download_day(day: int) -> str:
    print(f"Downloading input file for day {day}")
    assert 0 < day <= 12, f"Day {day} is out of range"

    response = requests.get(
        f"https://adventofcode.com/2026/day/{day}/input",
        cookies={"session": os.environ["session"]},
    )

    if response.ok:
        return response.text
    else:
        raise RuntimeError(f"Unable to download input for day {day}: {response.text}")
