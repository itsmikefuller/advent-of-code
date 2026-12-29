"""Test cases for Advent of Code 2026: Day 8"""
import pytest
from main import (
    create_mainboard,
    solve_mainboard
)

@pytest.mark.parametrize(
    "puzzle_input,solved_mainboard,print_time",
    [
        (
            """...#..
            ......
            F...F.
            L..7..
            ......
            ...#..""",
            """F-7#F7
            L.....
            F..JF.
            L..7..
            F.....
            L-J#LJ""",
            290521
        ),
        (
            """F-7
            |#|
            L-J""",
            """F-7
            |#|
            L-J""",
            50104
        ),
        (
            """..........
            .|.F..|...
            ..|....-..
            ...L.F-..J
            L...#...-.
            .....-...|
            ..7#L..|..
            |.........
            ..||..-.-.
            ..........""",
            """F7F-.....7
            |||F..|L..
            ..||FJL-..
            ...LJF-..J
            L..7#L..-7
            F..JF-.F7|
            |F7#L..|||
            |||F...JLJ
            ||||..---7
            LJLJL----J""",
            1853455
        )
    ]
)
def test_solve_mainboard(puzzle_input: str, solved_mainboard: str):
    mainboard = create_mainboard(puzzle_input)
    assert solve_mainboard(mainboard) == solved_mainboard
