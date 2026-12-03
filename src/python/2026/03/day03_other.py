from itertools import combinations, product
from operator import itemgetter
from timeit import timeit

from src.timing import Timing


class Solution:
    """Solutions to the problems."""

    def __init__(self, data: dict[tuple[int, int], str], width: int, height: int) -> None:
        self.data: dict[tuple[int, int], str] = data
        self.width: int = width
        self.height: int = height

    @classmethod
    def parse_input(cls) -> "Solution":
        """Parse the problem data input to be used.

        Returns:
            Solution:
                Class instance with the parsed input data.
        """
        forest: dict[tuple[int, int], str] = {}
        width, height = 0, 0
        with open("./inputs/2026/03/input.txt", "r") as file:
            lines = file.readlines()
            width = len(lines)
            for x, r in enumerate(lines):
                height = len(r)
                for y, c in enumerate(r):
                    if c == "#":
                        forest[(x, y)] = c

        return cls(data=forest, width=width, height=height)

    def lattice_squares(self, x: int, y: int, n: int):
        """All squares with corners on the grid."""
        for k in range(n):
            yield [(x + k, y), (x + n, y + k), (x + n - k, y + n), (x, y + n - k)]

    def part_01(self) -> None:
        """Solve Part 01 of the problem."""
        tlt: int = 0

        xs = sorted(set(map(itemgetter(0), self.data)))
        ys = sorted(set(map(itemgetter(1), self.data)))

        for x0, x1 in combinations(xs, 2):
            for y0, y1 in combinations(ys, 2):
                if y1 - y0 != x1 - x0:
                    continue
                corners = [(x0, y0), (x1, y0), (x0, y1), (x1, y1)]
                if any(corner not in self.data for corner in corners):
                    continue
                tlt += 1

        print(f"Part 01: {tlt}")

    def part_02(self) -> None:
        """Solve Part 02 of the problem."""
        tlt: int = 0

        for x, y in product(range(self.width), range(self.height)):
            for s in range(1, max(self.width, self.height)):
                for rotation in self.lattice_squares(x, y, s):
                    tlt += all(rotate in self.data for rotate in rotation)

        print(f"Part 02: {tlt}")


if __name__ == "__main__":
    sol: Solution = Solution.parse_input()

    print(Timing(timeit(sol.part_01, number=1)).result(), "\n")
    print(Timing(timeit(sol.part_02, number=1)).result(), "\n")
