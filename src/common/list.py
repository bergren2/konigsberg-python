from typing import TypeVar

T = TypeVar('T')

class List(list[T]):
    def get_counts(self) -> dict[T, int]:
        counts : dict[T, int] = {}
        for i in self:
            counts[i] = counts.get(i, 0) + 1
        return counts
