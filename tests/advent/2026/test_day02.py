from advent.year2026.day02 import Year2026Day02 as Day02
from tests.testhelpers.helpers import Helpers


def test_part1():
    assert Day02().solve_part1("obbvb") == 16
    assert Day02().solve_part1("roygbv") == 11
    assert Day02().solve_part1("vbgyor") == 30
    assert Day02().solve_part1("vvvvvv") == 35
    text = Helpers.get_resource("advent/2026/day02.txt").read_text()
    assert Day02().solve_part1(text) == 3914

def test_part2():
    assert Day02().solve_part2("rybryb") == 32
    assert Day02().solve_part2("vrvbvg") == 33
    assert Day02().solve_part2("groovyyoyo") == 55
    assert Day02().solve_part2("roygbvroygbvroygbv") == 103
    text = Helpers.get_resource("advent/2026/day02.txt").read_text()
    assert Day02().solve_part2(text) == 6451
