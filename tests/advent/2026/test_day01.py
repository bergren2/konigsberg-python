from advent.year2026.day01 import Year2026Day01 as Day01
from tests.testhelpers.helpers import Helpers


def test_part1():
    text = Helpers.get_resource("advent/2026/day01small.txt").read_text()
    assert Day01().solve_part1(text) == 186276
    text = Helpers.get_resource("advent/2026/day01large.txt").read_text()
    assert Day01().solve_part1(text) == 558775350

def test_part2():
    text = Helpers.get_resource("advent/2026/day01small.txt").read_text()
    assert Day01().solve_part2(text) == 193050
    text = Helpers.get_resource("advent/2026/day01large.txt").read_text()
    assert Day01().solve_part2(text) == 85599756
