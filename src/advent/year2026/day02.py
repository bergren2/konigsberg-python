from common.list import List


class Year2026Day02:
    RED: str = "r"
    ORANGE: str = "o"
    YELLOW: str = "y"
    GREEN: str = "g"
    BLUE: str = "b"
    VIOLET: str = "v"

    SPAN: str = "roygbv"

    def solve_part1(self, program: str) -> int:
        # traverse roygbvroygbvroygbvroy...
        # starts on RED
        cur_pos: str = self.RED
        dist: int = 0
        for cur_instruct in program:
            dist += self.roygbv_dist(cur_pos, cur_instruct)
            cur_pos = cur_instruct

        return dist

    def solve_part2(self, program: str) -> int:
        # rearrange program to travel the farthest
        counts = List(list(program)).get_counts()

        new_program: str  = (counts.get(self.RED, 0) * self.RED
            + counts.get(self.VIOLET, 0) * self.VIOLET
            + counts.get(self.BLUE, 0) * self.BLUE
            + counts.get(self.GREEN, 0) * self.GREEN
            + counts.get(self.YELLOW, 0) * self.YELLOW
            + counts.get(self.ORANGE, 0) * self.ORANGE)

        # do the usual
        cur_pos: str = self.RED
        dist: int = 0
        for cur_instruct in new_program:
            dist += self.roygbv_dist(cur_pos, cur_instruct)
            cur_pos = cur_instruct

        return dist

    def roygbv_dist(self, a: str, b: str) -> int:
        d = (self.SPAN.index(b) - self.SPAN.index(a)) % len(self.SPAN)

        if d == 0:
            return len(self.SPAN)
        else:
            return d
