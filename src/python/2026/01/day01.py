import math
from collections import Counter
from timeit import timeit

from src.timing import Timing


class Solution:
    """Solutions to the problems."""

    def __init__(self, data: list[int]) -> None:
        self.data: list[int] = data
        self.cnter: Counter = Counter(self.data)

    @classmethod
    def parse_input(cls) -> "Solution":
        """Parse the problem data input to be used.

        Returns:
            Solution:
                Class instance with the parsed input data.
        """
        with open("./inputs/2026/01/input.txt", "r") as file:
            values: list[int] = [*map(int, file.readlines())]

        return cls(data=values)

    def part_01(self) -> None:
        """Solve Part 01 of the problem."""
        tlt: int = math.prod([x[0] for x in self.cnter.most_common(3)], start=1)
        print(f"Part 01: {tlt}")

    def part_02(self) -> None:
        """Solve Part 02 of the problem."""
        tlt: int = math.prod([x[0] for x in list(sorted(self.cnter.items(), key=lambda x: x[1]))[:3]], start=1)
        print(f"Part 02: {tlt}")


if __name__ == "__main__":
    sol: Solution = Solution.parse_input()

    print(Timing(timeit(sol.part_01, number=1)).result(), "\n")
    print(Timing(timeit(sol.part_02, number=1)).result(), "\n")
