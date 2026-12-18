"""
Advent of Code 2026: Day 1
adventofcode.com/2026/day/1
"""
from collections import Counter
import os


def main():
    this_folder = os.path.dirname(os.path.abspath(__file__))
    puzzle_input = os.path.join(this_folder, "input.txt")

    # Part 1 - most common IDs
    with open(puzzle_input, "r") as f:
        ids_list = [int(line.strip()) for line in f.readlines()]
        ids_counter = Counter(ids_list)
    most_common_ids = ids_counter.most_common(3)
    most_common_ids_multiple = most_common_ids[0][0] * most_common_ids[1][0] * most_common_ids[2][0]
    print(f"Multiple of 3 most common ids: {most_common_ids_multiple}")

    # Part 2 - least common IDs
    least_common_ids = ids_counter.most_common()[:-4:-1]
    least_common_ids_multiple = least_common_ids[0][0] * least_common_ids[1][0] * least_common_ids[2][0]
    print(f"Multiple of 3 least common ids: {least_common_ids_multiple}")


if __name__ == "__main__":
    main()
