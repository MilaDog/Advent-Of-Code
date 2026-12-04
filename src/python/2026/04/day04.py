from itertools import batched, count, zip_longest
from timeit import timeit

from src.timing import Timing


class Solution:
    """Solutions to the problems."""

    def __init__(self, data: list[str]) -> None:
        self.data: list[str] = data

    @classmethod
    def parse_input(cls) -> "Solution":
        """Parse the problem data input to be used.

        Returns:
            Solution:
                Class instance with the parsed input data.
        """
        with open("./inputs/2026/04/input.txt", "r") as file:
            values: list[str] = [line.strip() for line in file.readlines()]

        return cls(data=values)

    def get_minimal_instructions(self, line: str) -> int:
        """Get the minimal number of instructions to validate the given `line` (barcode)."""
        cnt = 0

        for i in count(1):
            for option in zip_longest(*batched(line, i), fillvalue="?"):
                if len(set(option) - {"?"}) > 1:
                    break
            else:
                return i

        return cnt

    def part_01(self) -> None:
        """Solve Part 01 of the problem."""
        tlt: int = sum(self.get_minimal_instructions(barcode) for barcode in self.data)
        print(f"Part 01: {tlt}")

    def part_02(self) -> None:
        """Solve Part 02 of the problem."""
        tlt: int = self.get_minimal_instructions("".join(self.data))
        print(f"Part 02: {tlt}")


if __name__ == "__main__":
    sol: Solution = Solution.parse_input()

    print(Timing(timeit(sol.part_01, number=1)).result(), "\n")
    print(Timing(timeit(sol.part_02, number=1)).result(), "\n")
