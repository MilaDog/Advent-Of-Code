from timeit import timeit

from src.timing import Timing


class Solution:
    """Solutions to the problems."""

    def __init__(self, data: str) -> None:
        self.data: str = data
        self.pattern: str = "roygbv"

    @classmethod
    def parse_input(cls) -> "Solution":
        """Parse the problem data input to be used.

        Returns:
            Solution:
                Class instance with the parsed input data.
        """
        with open("./inputs/2026/02/input.txt", "r") as file:
            return cls(data=file.read().strip())

    def get_pattern_about_program_input(self, value: str) -> str:
        """Get the underlying pattern about the given input `value`.

        That is, if `value` is `r`, return `oygbvr`, ensuring `value` is at the end to give the maximum number of
        steps to get to the same `value` again.
        """
        indx: int = self.get_pattern_index(value)
        return self.pattern[indx + 1 :] + self.pattern[: indx + 1]

    def get_pattern_index(self, colour: str) -> int:
        """Get the starting index of the given `colour` in the pattern."""
        if colour not in self.pattern:
            return -1
        return self.pattern.index(colour)

    def part_01(self) -> None:
        """Solve Part 01 of the problem."""
        tlt: int = 0
        prev_program_step: str = "r"
        for p in self.data:
            new_pos: int = self.get_pattern_about_program_input(prev_program_step).index(p)
            tlt += new_pos + 1
            prev_program_step = p

        print(f"Part 01: {tlt}")

    def part_02(self) -> None:
        """Solve Part 02 of the problem."""
        pattern = list(self.data)

        tlt = 0
        curr_sym = "r"
        new_pattern = []

        while pattern:
            t = self.get_pattern_about_program_input(curr_sym)
            options = sorted([(c, t.index(c)) for c in set(pattern)], key=lambda x: x[1])
            best_c, best_amt = options[-1]
            new_pattern.append(best_c)
            tlt += best_amt + 1
            pattern.remove(best_c)
            curr_sym = best_c

        print(f"Part 02: {tlt}")


if __name__ == "__main__":
    sol: Solution = Solution.parse_input()

    print(Timing(timeit(sol.part_01, number=1)).result(), "\n")
    print(Timing(timeit(sol.part_02, number=1)).result(), "\n")
