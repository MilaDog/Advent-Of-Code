from itertools import combinations_with_replacement, permutations
from timeit import timeit
from typing import Iterable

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
        with open("./inputs/2026/05/input.txt", "r") as file:
            values: list[str] = file.read().strip().split(" ")

        return cls(data=values)

    def press_button(self, score: int, button: str, max_score_length: int = 0) -> int:
        """Press the given `button`, returning the updated `score`.

        Args:
            score (int): Current score.
            button (str): Button action.
            max_score_length (int): Max length of the score. Default is `0`, which ignores this.

        Return:
            int: Updated score.
        """
        score_copy: int = score

        match button[1:].replace("]", ""):
            case "bksp":
                score //= 10

            case "oct":
                score = int(oct(score)[2:])

            case x if "*" in button:
                num: int = int(x[1:])
                score *= num

            case x if "/" in button:
                num: int = int(x[1:])
                score //= num

            case x if "->" in button:
                a, b = x.split("->")
                score = int(str(score).replace(a, b))

            case x if x.isdigit():
                score = int(str(score) + x)

            case _:
                assert "Unknown button: " + button

        if max_score_length != 0 and max_score_length < len(str(score)):
            return score_copy
        return score

    def press_buttons(self, buttons: Iterable[str], max_score_length: int) -> int:
        """Press the buttons in the given order, returning the final score.

        Args:
            buttons (Iterable[str]): Iterable of buttons to press.
            max_score_length (int): Max length of the score. Default is `0`, which ignores this.

        Returns:
            int: Score from pressing all the buttons.
        """
        score: int = 0

        for button in buttons:
            score = self.press_button(score, button, max_score_length)

        return score

    def press_buttons_grouped(self, group_size: int = 3) -> int:
        """Press the buttons, returning the final value after pressing them all.

        Args:
            group_size (int): Size of the button groups.
            cap length.

        Returns:
            int: Score from pressing the buttons.
        """
        scores: set[int] = set()

        for i in range(1, group_size + 1):
            for group_c in combinations_with_replacement(self.data, i):
                for group_p in permutations(group_c, i):
                    score = self.press_buttons(group_p, 0)
                    scores.add(score)

        return sum(scores)

    def press_all_buttons(self, max_score_length: int = 0) -> int:
        """Press all the buttons, returning the score of the buttons pressed, capped at the given `max_score_length`.

        Args:
            max_score_length (int): Max length of the score from the button pressed. Default is `0` which does not

        Returns:
            int: Score from pressing all possible button scores.
        """
        unique: set[int] = {0}
        stack: list[int] = [0]

        while stack:
            prev_score = stack.pop()

            for button in self.data:
                new_score = self.press_button(prev_score, button, max_score_length)

                if new_score not in unique:
                    stack.append(new_score)
                    unique.add(new_score)

        return sum(unique)

    def part_01(self) -> None:
        """Solve Part 01 of the problem."""
        tlt: int = self.press_buttons_grouped()
        print(f"Part 01: {tlt}")

    def part_02(self) -> None:
        """Solve Part 02 of the problem."""
        tlt: int = self.press_all_buttons(max_score_length=4)
        print(f"Part 02: {tlt}")


if __name__ == "__main__":
    sol: Solution = Solution.parse_input()

    print(Timing(timeit(sol.part_01, number=1)).result(), "\n")
    print(Timing(timeit(sol.part_02, number=1)).result(), "\n")
