"""
--- Day 4: Printing Department ---
You ride the escalator down to the printing department. They're clearly getting ready for Christmas; they have lots of large rolls of paper everywhere, and there's even a massive printer in the corner (to handle the really big print jobs).

Decorating here will be easy: they can make their own decorations. What you really need is a way to get further into the North Pole base while the elevators are offline.

"Actually, maybe we can help with that," one of the Elves replies when you ask for help. "We're pretty sure there's a cafeteria on the other side of the back wall. If we could break through the wall, you'd be able to keep moving. It's too bad all of our forklifts are so busy moving those big rolls of paper around."

If you can optimize the work the forklifts are doing, maybe they would have time to spare to break through the wall.

The rolls of paper (@) are arranged on a large grid; the Elves even have a helpful diagram (your puzzle input) indicating where everything is located.

For example:

..@@.@@@@.
@@@.@.@.@@
@@@@@.@.@@
@.@@@@..@.
@@.@@@@.@@
.@@@@@@@.@
.@.@.@.@@@
@.@@@.@@@@
.@@@@@@@@.
@.@.@@@.@.
The forklifts can only access a roll of paper if there are fewer than four rolls of paper in the eight adjacent positions. If you can figure out which rolls of paper the forklifts can access, they'll spend less time looking and more time breaking down the wall to the cafeteria.

In this example, there are 13 rolls of paper that can be accessed by a forklift (marked with x):

..xx.xx@x.
x@@.@.@.@@
@@@@@.x.@@
@.@@@@..@.
x@.@@@@.@x
.@@@@@@@.@
.@.@.@.@@@
x.@@@.@@@@
.@@@@@@@@.
x.x.@@@.x.
Consider your complete diagram of the paper roll locations. How many rolls of paper can be accessed by a forklift?
"""

import os
DIRPATH = os.path.dirname(__file__)


def main():
    # part_1()
    part_2()

def load_grid(filepath: str = os.path.join(DIRPATH, "input.txt")) -> list[str]:
    with open(filepath, 'r') as f:
        return [line.replace('\n','') for line in f.readlines()]

def part_1():
    solution = 0
    grid: list[str] = load_grid()
    for line_idx, line in enumerate(grid):
        for roll_idx, roll in enumerate(line):
            print(f"Current roll at idx ({line_idx}, {roll_idx}): {roll}")
            if is_roll(roll):
                solution += (num_adjacent_rolls(grid, line_idx, roll_idx) < 4)
                print(f"  Solution now: {solution}")
    print(f"Number of accessible rolls: {solution}")
    
def num_adjacent_rolls(grid: list[str], line_idx: int, roll_idx: int) -> int:
    """Return the number of rolls around the provided roll (given by line_idx, roll_idx)."""
    num_adjacent_rolls = 0
    # Co-ordinates of (up to) 8 adjacent rolls
    adjacent_roll_idxs = [
        (lidx, ridx) 
        for lidx in {line_idx + 1, line_idx, line_idx - 1} - {-1, len(grid)}
        for ridx in {roll_idx + 1, roll_idx, roll_idx - 1} - {-1, len(grid)}
    ]
    adjacent_roll_idxs.remove((line_idx, roll_idx))
    print(f"  Adjacent roll idxs: {adjacent_roll_idxs}")
    # Visit each adjacent roll
    for adjacent_roll_idx in adjacent_roll_idxs:
        try:
            lidx, ridx = adjacent_roll_idx
            roll = grid[lidx][ridx]
            if is_roll(roll):
                num_adjacent_rolls += 1
        except IndexError:
            continue
    print(f"  Number of adjacent rolls: {num_adjacent_rolls}")
    return num_adjacent_rolls

def is_roll(roll: str) -> bool:
    """Return True if the current position is a roll."""
    return (roll == "@")


"""
--- Part Two ---
Now, the Elves just need help accessing as much of the paper as they can.

Once a roll of paper can be accessed by a forklift, it can be removed. Once a roll of paper is removed, the forklifts might be able to access more rolls of paper, which they might also be able to remove. How many total rolls of paper could the Elves remove if they keep repeating this process?

Starting with the same example as above, here is one way you could remove as many rolls of paper as possible, using highlighted @ to indicate that a roll of paper is about to be removed, and using x to indicate that a roll of paper was just removed:

Initial state:
..@@.@@@@.
@@@.@.@.@@
@@@@@.@.@@
@.@@@@..@.
@@.@@@@.@@
.@@@@@@@.@
.@.@.@.@@@
@.@@@.@@@@
.@@@@@@@@.
@.@.@@@.@.

Remove 13 rolls of paper:
..xx.xx@x.
x@@.@.@.@@
@@@@@.x.@@
@.@@@@..@.
x@.@@@@.@x
.@@@@@@@.@
.@.@.@.@@@
x.@@@.@@@@
.@@@@@@@@.
x.x.@@@.x.

Remove 12 rolls of paper:
.......x..
.@@.x.x.@x
x@@@@...@@
x.@@@@..x.
.@.@@@@.x.
.x@@@@@@.x
.x.@.@.@@@
..@@@.@@@@
.x@@@@@@@.
....@@@...

Remove 7 rolls of paper:
..........
.x@.....x.
.@@@@...xx
..@@@@....
.x.@@@@...
..@@@@@@..
...@.@.@@x
..@@@.@@@@
..x@@@@@@.
....@@@...

Remove 5 rolls of paper:
..........
..x.......
.x@@@.....
..@@@@....
...@@@@...
..x@@@@@..
...@.@.@@.
..x@@.@@@x
...@@@@@@.
....@@@...

Remove 2 rolls of paper:
..........
..........
..x@@.....
..@@@@....
...@@@@...
...@@@@@..
...@.@.@@.
...@@.@@@.
...@@@@@x.
....@@@...

Remove 1 roll of paper:
..........
..........
...@@.....
..x@@@....
...@@@@...
...@@@@@..
...@.@.@@.
...@@.@@@.
...@@@@@..
....@@@...

Remove 1 roll of paper:
..........
..........
...x@.....
...@@@....
...@@@@...
...@@@@@..
...@.@.@@.
...@@.@@@.
...@@@@@..
....@@@...

Remove 1 roll of paper:
..........
..........
....x.....
...@@@....
...@@@@...
...@@@@@..
...@.@.@@.
...@@.@@@.
...@@@@@..
....@@@...

Remove 1 roll of paper:
..........
..........
..........
...x@@....
...@@@@...
...@@@@@..
...@.@.@@.
...@@.@@@.
...@@@@@..
....@@@...
Stop once no more rolls of paper are accessible by a forklift. In this example, a total of 43 rolls of paper can be removed.

Start with your original diagram. How many rolls of paper in total can be removed by the Elves and their forklifts?
"""

def part_2():
    removed_rolls = 0
    grid: list[str] = load_grid()
    iteration_changes: int = 1 # initial setup to get in iteration loop
    iteration_number: int = 0
    # Iterate
    while (iteration_changes > 0):
        iteration_number += 1
        print(f"Iteration number: {iteration_number}")
        iteration_changes = 0 # record number of removed rolls in this iteration
        updated_grid: list[str] = [] # store updates required to lines at end of iteration
        # Remove all accessible rolls
        for line_idx, line in enumerate(grid):
            updated_line = str(line)
            for roll_idx, roll in enumerate(line):
                print(f"  Line: {line}")
                print(f"  Current roll at idx ({line_idx}, {roll_idx}): {roll}")
                if is_roll(roll):
                    if (num_adjacent_rolls(grid, line_idx, roll_idx) < 4): # if roll is accessible
                        updated_line = updated_line[:roll_idx] + '.' + updated_line[roll_idx+1:] # replace roll in line with .
                        removed_rolls += 1
                        iteration_changes += 1
            updated_grid.append(updated_line)
        grid = updated_grid
    print(removed_rolls)


if __name__ == "__main__":
    main()
