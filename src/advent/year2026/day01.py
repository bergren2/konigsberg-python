class Year2026Day01:
    def solve_part1(self, text: str) -> int:
        # find the three most common IDs
        counts = self._parse_counts(text)
        sorted_counts = sorted(counts.items(), key=lambda item : item[1], reverse=True)

        return sorted_counts[0][0] * sorted_counts[1][0] * sorted_counts[2][0]

    def solve_part2(self, text: str) -> int:
        # find the three least common IDs
        counts = self._parse_counts(text)
        sorted_counts = sorted(counts.items(), key=lambda item : item[1])

        return sorted_counts[0][0] * sorted_counts[1][0] * sorted_counts[2][0]

    @staticmethod
    def _parse_counts(text: str)-> dict[int, int]:
        # input is a linebreak-delimited list of IDs
        ids = list(map(int, text.splitlines()))

        counts : dict[int, int] = {}
        for i in ids:
            counts[i] = counts.get(i, 0) + 1
        return counts