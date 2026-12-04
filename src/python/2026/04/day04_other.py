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
        """Get the minimal number of instructions to validate the given `line` (barcode).

        Idea:
        - For the given barcode:
            - iterate over the possible lengths of instructions that would validate the barcode, that is,
            from 1 to the length of the line itself.
            - group the characters according to this length, that is, if the length of the instruction is 2,
            then a character at position i is group with those at positions i+2, i+4 etc.
            - iterate over these groups, discarding the wildcard `?`.
            - if the length of the set of these groups is greater than one, that potential instruction length is
            invalid since multiple instructions map to that given position.
            - if the potential instruction length is valid, return its length.
        """
        for lngth in range(1, len(line) + 1):
            valid: bool = True
            possible_values: dict[int, set[str]] = {i: set() for i in range(lngth)}

            for i, c in enumerate(line):
                possible_values[i % lngth].add(c)

            for k, v in possible_values.items():
                v.discard("?")
                if len(v) > 1:
                    valid = False
                    break

            if valid:
                return lngth

        return 0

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
