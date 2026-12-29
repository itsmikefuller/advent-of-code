"""
Advent of Code 2026: Day 5
adventofcode.com/2026/day/5

Learning outcomes: late binding (need to define static factors in keyword args)
"""
from collections.abc import Callable
from dataclasses import dataclass, field
from itertools import product

TEST_INPUT = "[9] [*9] [/2] [1->9] [oct] [bksp]"
PUZZLE_INPUT = "[*9] [bksp] [oct] [/2] [9] [0->1] [*7] [5] [1->9]"


def main(test=False):
    puzzle_input = TEST_INPUT if test else PUZZLE_INPUT
    microwave_instructions_to_program = [instruction.replace("[", "").replace("]", "") for instruction in puzzle_input.split()]
    print(f"Instructions to program: {microwave_instructions_to_program}")

    # Part 1
    microwave = Microwave(microwave_instructions_to_program)
    sum_all_values_up_to_n_instructions(microwave, n=3)

    # Part 2
    sum_all_values_up_to_n_digits(microwave, n=4)


@dataclass
class Microwave:
    instructions_to_program: list[str] # e.g. ["9", "*9", "/2", "1->9", "oct", "bksp"]
    value: int = 0
    instructions: list[Callable[[int], int]] = field(default_factory=list)
    
    def __post_init__(self):
        for instruction in self.instructions_to_program:
            if "->" == instruction[1:3]:
                before_char, after_char = instruction.split("->")
                self.instructions.append(lambda x, before=before_char, after=after_char: int(str(x).replace(before, after)))
            elif "*" == instruction[0]:
                multiplication_factor = int(instruction[1:])
                self.instructions.append(lambda x, factor=multiplication_factor: x * factor)
            elif "/" == instruction[0]:
                division_factor = int(instruction[1:])
                self.instructions.append(lambda x, factor=division_factor: x // factor)
            elif "oct" == instruction:
                self.instructions.append(lambda x: int(str(oct(x))[2:])) # octal representation (remove prefix "0o")
            elif "bksp" == instruction:
                self.instructions.append(lambda x: int(str(x)[:-1]) if len(str(x)) > 1 else 0)
            else:
                self.instructions.append(lambda x, digit=int(instruction): int(str(x) + str(digit)) if x != 0 else digit)

    def reset(self):
        self.value = 0


def sum_all_values_up_to_n_instructions(microwave: Microwave, n: int) -> int:
    """For a given microwave, find the sum of all possible values achievable in <= n presses."""
    possible_values: set[int] = {0}
    for instruction_set in product(microwave.instructions, repeat=n):
        value = microwave.value
        for instruction in instruction_set:
            value = instruction(value)
            possible_values.add(value)
        microwave.reset()
    print(f"Possible values after {n} instructions:")
    print(sorted(possible_values))
    print(f"Sum of all possible values using {n} instructions: {sum(possible_values)}")


def sum_all_values_up_to_n_digits(microwave: Microwave, n: int) -> int:
    """For a given microwave, find the sum of all achievable values with <= n max digits, using any number of presses."""
    possible_values: set[int] = {0}
    possible_values_size_change = 1
    while possible_values_size_change > 0:
        possible_values_size_before = len(possible_values)
        new_possible_values = {
            instruction(starting_value)
            for instruction in microwave.instructions
            for starting_value in possible_values
            if len(str(instruction(starting_value))) <= n
        }
        possible_values |= new_possible_values
        possible_values_size_after = len(possible_values)
        possible_values_size_change = possible_values_size_after - possible_values_size_before
    print(f"Sum of all possible values up to {n} digits: {sum(possible_values)}")


if __name__ == "__main__":
    main(test=True)
    main()
