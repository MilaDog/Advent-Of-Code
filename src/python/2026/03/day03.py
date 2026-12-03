import math
from dataclasses import dataclass
from itertools import product
from timeit import timeit

from src.timing import Timing


@dataclass
class Square:
    """Square within the grid."""

    top_left_corner: tuple[int, int]
    top_right_corner: tuple[int, int]
    bottom_left_corner: tuple[int, int]
    bottom_right_corner: tuple[int, int]

    def get_corners(self) -> list[tuple[int, int]]:
        """Get all the corners of the square."""
        return [self.top_left_corner, self.top_right_corner, self.bottom_left_corner, self.bottom_right_corner]

    def get_center(self) -> tuple[float, float]:
        """Get the centre of the square."""
        (x1, y1), (x2, y2) = self.top_left_corner, self.bottom_right_corner

        return (x1 + x2) / 2, (y1 + y2) / 2

    def rotate(self, degrees: int | float) -> "Square":
        """Rotate (and shrink) the square by the given `degrees`, returning a new square."""
        if degrees % 90 == 0:
            return self

        # Snap to nearest valid square
        n = abs(self.top_right_corner[1] - self.top_left_corner[1])
        k = round(n * math.tan(math.radians(degrees)) / (1 + math.tan(math.radians(degrees))))
        k = min(k, n - 1)
        degrees = math.degrees(math.atan2(k, n - k))

        angle_rad = math.radians(degrees)
        scale = 1 / (abs(math.cos(angle_rad)) + abs(math.sin(angle_rad)))
        cos_theta = math.cos(angle_rad) * scale
        sin_theta = math.sin(angle_rad) * scale
        px, py = self.get_center()
        rotated_vertices = []

        for x, y in self.get_corners():
            dx, dy = x - px, y - py
            new_x = dx * cos_theta - dy * sin_theta
            new_y = dx * sin_theta + dy * cos_theta
            rotated_vertices.append((round(new_x + px), round(new_y + py)))

        return Square(*rotated_vertices)

    def __str__(self):  # used for debug purposes
        corners = set(self.get_corners())
        rows = [r for r, _ in corners]
        cols = [c for _, c in corners]
        return "\n".join(
            "".join("#" if (r, c) in corners else "." for c in range(min(cols), max(cols) + 1))
            for r in range(min(rows), max(rows) + 1)
        )

    def __eq__(self, other):
        if not isinstance(other, Square):
            return False
        return set(self.get_corners()) == set(other.get_corners())

    def __hash__(self):
        return hash(frozenset(self.get_corners()))


@dataclass
class Forest:
    """Grid fo a forest."""

    grid: list[list[str]]

    @classmethod
    def parse(cls, line: str) -> "Forest":
        """Parse the given line and return the created `Forest` object."""
        return cls(grid=[list(r.strip()) for r in line.split("\n")])

    def is_valid_square(self, square: Square) -> bool:
        """Whether the constructed square is valid within the grid."""
        try:
            if len(set(square.get_corners())) != 4:
                return False

            return all(self.grid[a][b] == "#" for a, b in square.get_corners())
        except IndexError:
            return False

    # def count_squares(self, include_rotated_squares: bool = False) -> int:
    #     """Count the number of formed squares in the grid.
    #
    #     Idea:
    #         - For each `offset`, that is the valid length of the side of the square, fitting in the underlying grid.
    #             - compute rotation angles for the square
    #             - then for each position (x, y) in the grid, only up to the length of the square side
    #                 - make the square
    #                 - rotate the square for each angle
    #                 - count number of valid squares (present in underlying grid)
    #     """
    #     l, w = len(self.grid), len(self.grid[0])
    #
    #     tlt = 0
    #
    #     for offset in range(1, max(l, w)):
    #         angles: list[float] = [math.degrees(math.atan2(k, offset - k)) for k in range(offset)] if (
    #             include_rotated_squares) else [
    #             0]
    #
    #         for x, y in product(range(l - offset), range(w - offset)):
    #             square = Square((x, y), (x, y + offset), (x + offset, y), (x + offset, y + offset))
    #             tlt += sum(self.is_valid_square(square.rotate(degree)) for degree in angles)
    #
    #     return tlt

    def count_squares(self, include_rotated_squares: bool = False) -> int:
        """Count the number of formed squares in the grid.

        Idea:
            - Similar to the original one, but with the below changes to improve on runtime.

        Changes:
            - Rotation doesn't depend on location of square (original did)
            - One base square for the given `offset` (original made a new square for each position and offset)
                - Determine all rotation angles of this (same as original)
                - Reuse corner offsets (not used in original)
        """
        lngth, width = len(self.grid), len(self.grid[0])

        tlt = 0
        for offset in range(1, min(lngth, width)):
            base = Square((0, 0), (0, offset), (offset, 0), (offset, offset))
            angles = (
                [math.degrees(math.atan2(k, offset - k)) for k in range(offset)] if include_rotated_squares else [0]
            )

            for degree in angles:
                (a, b), (c, d), (e, f), (g, h) = base.rotate(degree).get_corners()

                for x, y in product(range(lngth - offset), range(width - offset)):
                    if (
                        self.grid[x + a][y + b] == "#"
                        and self.grid[x + c][y + d] == "#"
                        and self.grid[x + e][y + f] == "#"
                        and self.grid[x + g][y + h] == "#"
                    ):
                        tlt += 1

        return tlt


class Solution:
    """Solutions to the problems."""

    def __init__(self, data: Forest) -> None:
        self.forest: Forest = data

    @classmethod
    def parse_input(cls) -> "Solution":
        """Parse the problem data input to be used.

        Returns:
            Solution:
                Class instance with the parsed input data.
        """
        content: str = ""
        with open("./inputs/2026/03/input.txt", "r") as file:
            content = file.read().strip()

        return cls(data=Forest.parse(content))

    def part_01(self) -> None:
        """Solve Part 01 of the problem."""
        print(f"Part 01: {self.forest.count_squares()}")

    def part_02(self) -> None:
        """Solve Part 02 of the problem."""
        print(f"Part 02: {self.forest.count_squares(include_rotated_squares=True)}")


if __name__ == "__main__":
    sol: Solution = Solution.parse_input()

    print(Timing(timeit(sol.part_01, number=1)).result(), "\n")
    print(Timing(timeit(sol.part_02, number=1)).result(), "\n")
