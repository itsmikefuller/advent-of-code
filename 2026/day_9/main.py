"""Advent of Code 2026: Day 9
adventofcode.com/2026/day/9
"""
import os
from dataclasses import dataclass, field

import numpy as np


@dataclass(frozen=True)
class Mainboard:
    blueprint_path: str
    grid: np.array
    cost: int = field(default=0)

    def _super__init__(self):
        self.create_from_blueprint()

    def create_from_blueprint(self, blueprint: str = "") -> None:
        """Return the puzzle input file as an array of characters."""
        if blueprint:
            self.grid = [list(line) for line in blueprint.splitlines()]
        with open(self.blueprint_path, "r", encoding="utf_8") as f:
            self.grid = [list(line) for line in f]

    def solve(self) -> None:
        # TODO
        pass


def main():
    this_folder = os.path.dirname(os.path.abspath(__file__))
    puzzle_input = os.path.join(this_folder, "input.txt")

    mainboard: list[list[str]] = Mainboard(puzzle_input)
    mainboard.solve()
    print(mainboard.grid)


def solve_mainboard(mainboard: str) -> str:
    """Fill in the missing traces in a given mainboard."""
    mainboard = resolve_corners(mainboard)
    mainboard = resolve_edges(mainboard)
    return mainboard


def resolve_corners(mainboard: list[list[str]]) -> str:
    """Fill in the missing corners of a mainboard."""
    lines = mainboard.splitlines()

    lines[0] = "F" + lines[0][1:-1] + "7"
    lines[-1] = "L" + lines[-1][1:-1] + "J"

    return "\n".join(lines)


def resolve_edges(mainboard: str) -> str:
    """Fill in the traces around obstructions on edges."""
    # TODO


if __name__ == "__main__":
    main()
