"""
Advent of Code 2026: Day 5
adventofcode.com/2026/day/5
"""
from collections.abc import Callable
from dataclasses import dataclass
from itertools import product

TEST_INPUT = "[9] [*9] [/2] [1->9] [oct] [bksp]"
PUZZLE_INPUT = "[*9] [bksp] [oct] [/2] [9] [0->1] [*7] [5] [1->9]"


def main(test=False):
    puzzle_input = TEST_INPUT if test else PUZZLE_INPUT
    microwave_instructions = [
        instruction.replace("[", "").replace("]", "") 
        for instruction in puzzle_input.split()
    ]
    microwave = Microwave(microwave_instructions)
    print(f"Instructions to program: {microwave.instructions_to_program}")

    # Part 1
    NUM_INSTRUCTIONS = 3
    possible_values = set()
    for instruction_set in product(microwave.instructions, repeat=NUM_INSTRUCTIONS):
        value = microwave.value
        for instruction in instruction_set:
            value = instruction(value)
        possible_values.add(value)
        microwave.reset()
    print(f"Possible values after {NUM_INSTRUCTIONS} instructions:")
    print(sorted(possible_values))
    print(f"Sum of all possible values: {sum(possible_values)}")


@dataclass
class Microwave:
    instructions_to_program: list[str]
    value: int = 0
    
    def __post_init__(self):
        self.instructions: list[Callable[[int], int]] = []
        for instruction in self.instructions_to_program:
            if "->" in instruction:
                before_char = instruction.split("->")[0]
                after_char = instruction.split("->")[1]
                self.instructions.append(lambda x, before=before_char, after=after_char: int(str(x).replace(before, after)))
            elif "*" in instruction:
                multiplication_factor = int(instruction[1:])
                self.instructions.append(lambda x, factor=multiplication_factor: x * factor)
            elif "/" in instruction:
                division_factor = int(instruction[1:])
                self.instructions.append(lambda x, factor=division_factor: x // factor)
            elif "oct" in instruction:
                self.instructions.append(lambda x: int(str(oct(x))[2:]))
            elif "bksp" in instruction:
                self.instructions.append(lambda x: int(str(x)[:-1]) if len(str(x)) > 1 else 0)
            else:
                self.instructions.append(lambda x, digit=int(instruction): int(str(x) + str(digit)) if x != 0 else digit)

    def reset(self):
        self.value = 0


if __name__ == "__main__":
    main(test=True)
    main()
