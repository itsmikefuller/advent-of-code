"""
Advent of Code 2026: Day 3
adventofcode.com/2026/day/3
"""
import os


def main():
    # Part 1 - number of squares (unrotated)
    forest = create_forest()
    num_squares = sum([
        number_of_trees(forest, size)
        for size in range(2, len(forest) + 1)
    ])
    print(f"Total number of squares: {num_squares}")

    # Test Part 2
    test_forest = create_forest(test=True)
    num_squares_rotated = sum([
        number_of_trees(test_forest, size, rotate=True) 
        for size in range(2, len(test_forest) + 1)
    ])
    print(f"Total number of rotated squares: {num_squares_rotated}")
    assert num_squares_rotated == 196
    
    # Part 2 - number of squares (rotated)
    num_rotated_squares = sum([
        number_of_trees(forest, size, rotate=True)
        for size in range(2, len(forest) + 1)
    ])
    print(f"Total number of rotated squares: {num_rotated_squares}")


def create_forest(test: bool = False) -> list[list[bool]]:
    """Create an array represting the forest. A tree is present in index 
    [i][j] if forest[i][j] == True.
    """
    this_folder = os.path.dirname(os.path.abspath(__file__))
    puzzle_input = os.path.join(this_folder, f"{"test_" if test else ""}input.txt")
    with open(puzzle_input, "r") as f:
        return [[(char == "#") for char in line] for line in f.readlines()]


def number_of_trees(forest: list[list[bool]], size: int, rotate: bool = False) -> int:
    """Return the number of trees of the given size in the forest."""
    return sum([
        all([
            forest[row][col + i],
            forest[row + i][col + size - 1],
            forest[row + size - 1 - i][col],
            forest[row + size - 1][col + size - 1 - i]
        ])
        for row in range(len(forest) - size + 1)
        for col in range(len(forest) - size + 1)
        for i in range((size - 1) if rotate else 1)
    ])


if __name__ == "__main__":
    main()
