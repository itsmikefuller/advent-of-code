"""
Advent of Code 2025 - Day 6
Trash Compactor
"""

import os
DIRPATH = os.path.dirname(__file__)

from math import prod


def main():
    part_1()
    part_2()
    
def load_input(filepath: str = os.path.join(DIRPATH, "test_input.txt")) -> list[list[int | str]]:
    """Load problems from an input text file into a list of list[str]s.
    The final list contains all the operations."""
    problems = []
    with open(filepath, 'r') as f:
        lines = [line.replace('\n','') for line in f.readlines()]
        for line in lines:
            chars = line.split()
            problems.append(chars)
        for idx, numbers in enumerate(problems[:-1]):
            problems[idx] = [int(n) for n in numbers]
    return problems


"""
After helping the Elves in the kitchen, you were taking a break and helping them
re-enact a movie scene when you over-enthusiastically jumped into the garbage chute!

A brief fall later, you find yourself in a garbage smasher. Unfortunately, the
door's been magnetically sealed.

As you try to find a way out, you are approached by a family of cephalopods! They're
pretty sure they can get the door open, but it will take some time. While you wait,
they're curious if you can help the youngest cephalopod with her math homework.

Cephalopod math doesn't look that different from normal math. The math worksheet
(your puzzle input) consists of a list of problems; each problem has a group of
numbers that need to be either added (+) or multiplied (*) together.

However, the problems are arranged a little strangely; they seem to be presented next
to each other in a very long horizontal list. For example:

123 328  51 64 
 45 64  387 23 
  6 98  215 314
*   +   *   +  
Each problem's numbers are arranged vertically; at the bottom of the problem is the
symbol for the operation that needs to be performed. Problems are separated by a full
column of only spaces. The left/right alignment of numbers within each problem can be
ignored.

So, this worksheet contains four problems:

123 * 45 * 6 = 33210
328 + 64 + 98 = 490
51 * 387 * 215 = 4243455
64 + 23 + 314 = 401
To check their work, cephalopod students are given the grand total of adding together
all of the answers to the individual problems. In this worksheet, the grand total is
33210 + 490 + 4243455 + 401 = 4277556.

Of course, the actual worksheet is much wider. You'll need to make sure to unroll it
completely so that you can read the problems clearly.

Solve the problems on the math worksheet. What is the grand total found by adding
together all of the answers to the individual problems?
"""

def part_1():
    grand_total = 0
    problems: list[list] = load_input()
    print(f"Problems: {problems}")
    num_problems = len(problems[0])
    for i in range(num_problems):
        numbers = [p[i] for p in problems[:-1]]
        operation = problems[-1][i]
        grand_total += solve_problem(numbers, operation)
    print(f"Grand total: {grand_total}") # 4076006202939


def solve_problem(numbers: list[int], operation: str) -> int:
    """Solve a homework problem.
    For example: numbers = [64, 23, 314], operation='+'
    Returns: 401."""
    if operation == "+":
        return sum(numbers)
    elif operation == "*":
        return prod(numbers)
    else:
        return 0

"""
The big cephalopods come back to check on how things are going. When they see that
your grand total doesn't match the one expected by the worksheet, they realize they
forgot to explain how to read cephalopod math.

Cephalopod math is written right-to-left in columns. Each number is given in its own
column, with the most significant digit at the top and the least significant digit at
the bottom. (Problems are still separated with a column consisting only of spaces,
and the symbol at the bottom of the problem is still the operator to use.)

Here's the example worksheet again:

123 328  51 64 
 45 64  387 23 
  6 98  215 314
*   +   *   +  
Reading the problems right-to-left one column at a time, the problems are now quite
different:

The rightmost problem is 4 + 431 + 623 = 1058
The second problem from the right is 175 * 581 * 32 = 3253600
The third problem from the right is 8 + 248 + 369 = 625
Finally, the leftmost problem is 356 * 24 * 1 = 8544
Now, the grand total is 1058 + 3253600 + 625 + 8544 = 3263827.

Solve the problems on the math worksheet again. What is the grand total found by
adding together all of the answers to the individual problems?
"""

def part_2():
    grand_total = 0
    problems: list[list] = load_input_from_right()
    print(f"Problems: {problems}")
    for problem in problems:
        numbers = problem[:-1]
        operation = problem[-1]
        grand_total += solve_problem(numbers, operation)
    print(f"Grand total: {grand_total}")

def load_input_from_right(filepath: str = os.path.join(DIRPATH, "input.txt")) -> list[list[int | str]]:
    """Load problems from an input text file into a list of list[str]s.
    The format is slightly different to Part 1: output looks like
    [[1, 24, 356, "*"], [369, 248, 8, "+"], ...]."""
    problems = []
    with open(filepath, 'r') as f:
        lines = [line.replace('\n','') for line in f.readlines()]
        print(f"Lines: {lines}")
        line_length: int = len(lines[0])
        # Read backwards
        problem = []
        for i in range(line_length -1, -1, -1):
            print(f"Compiling vertical number at character {i}")
            vertical_number = ""
            # Compile vertical number
            for line in lines:
                vertical_number += line[i]
            # If vertical number is just a number
            if vertical_number[-1] == " " and vertical_number.strip() != "":
                problem.append(int(vertical_number.strip()))
            # If vertical number is final number in problem (with operation at end)
            elif vertical_number[-1] != " ":
                problem.append(int(vertical_number[:-1]))
                problem.append(vertical_number[-1])
                problems.append(problem)
                problem = [] # reset problem
            # If vertical number is whitespace (end of problem)
            elif vertical_number.strip() is None:
                continue
        return problems

if __name__ == "__main__":
    main()
