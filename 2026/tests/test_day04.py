import pytest

from aoc.day04 import find_minimum_pattern

samples = [
    ("rgbrgbrgbr", 3),
    ("?rv", 2),
    ("o??v???y", 5),
    ("??bg?v??", 4),
    ("??b?????", 1),
    ("???", 1),
]


@pytest.mark.parametrize("code,expected", samples)
def test_barcode_generation(code: str, expected: int) -> None:
    assert find_minimum_pattern(code) == expected
