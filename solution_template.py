"""
Advent of Code 20XX - Day X
"""

import os
DIRPATH = os.path.dirname(__file__)


def main():
    part_1()
    part_2()
    
def load_input(filepath: str = os.path.join(DIRPATH, "input.txt")) -> list[str]:
    """Load input file into a list."""
    with open(filepath, 'r') as f:
        return [line.replace('\n','') for line in f.readlines()]

"""
ADD PART 1 DETAILS HERE
"""

def part_1():
    pass

"""
ADD PART 2 DETAILS HERE
"""

def part_2():
    pass

if __name__ == "__main__":
    main()
