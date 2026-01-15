"""
Advent of Code 2025 - Day 10
Factory

https://adventofcode.com/2025/day/10#part2
"""

import os
from itertools import combinations

DIRPATH = os.path.dirname(__file__)
INPUT_FILE = "input.txt"
TEST_INPUT_FILE = "test_input.txt"


def main(test=False):
    input_filepath = os.path.join(DIRPATH, (TEST_INPUT_FILE if test else INPUT_FILE))
    machines: list[str] = load_input(input_filepath)
    parsed_machines = [parse_machine(machine) for machine in machines]
    
    print(f'Part 1 solution: fewest number of presses (aggregated) is {fewest_num_presses(parsed_machines)}')
    print(f'Part 2 solution: TODO')


def load_input(filepath: str) -> list[str]:
    """Load input file into a list."""
    with open(filepath, 'r') as f:
        return [line.strip('\n') for line in f.readlines()]
    

class Machine:
    def __init__(self, 
                 lights_to_match: list[bool],
                 buttons: list[set[int]],
                 joltage_requirements: list[int]
                 ):
        self.lights_to_match = lights_to_match
        self.current_lights = [False] * len(self.lights_to_match)
        self.buttons = buttons
        self.joltage_requirements = joltage_requirements

    def __repr__(self):
        return f"Machine({self.lights_to_match=}, {self.buttons=}, {self.joltage_requirements=})"

    def switch(self, light_idx: int):
        """Switch a light given by its index."""
        self.current_lights[light_idx] = not self.current_lights[light_idx]

    def reset(self):
        """Turn off all indicator lights."""
        self.current_lights = [False] * len(self.lights_to_match)


def parse_machine(machine: str) -> Machine:
    """Convert a machine description into a Machine object.
    
    For example, the input

    '[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}'

    converts to 

    Machine(
        lights=[False, True, True, False],
        buttons=[{3}, {1, 3}, {2}, {2, 3}, {0, 2}, {0, 1}],
        joltage_requirements=[3, 5, 4, 7]
    )
    """
    machine_components = machine.split(" ")
    lights_to_match = [(light == '#') for light in machine_components[0][1:-1]]
    buttons = [
        {int(x) for x in button.strip("()").split(",")}
        for button in machine_components[1:-1]
    ]
    joltage_requirements = [int(req) for req in machine_components[-1][1:-1].split(',')]
    return Machine(
        lights_to_match=lights_to_match,
        buttons=buttons,
        joltage_requirements=joltage_requirements
    )

def min_number_button_presses(machine: Machine) -> int:
    """Brute force algorithm to determine the least number of button presses to start a machine."""
    num_buttons = len(machine.buttons)
    num_lights = len(machine.current_lights)
    for k in range(num_buttons + 1):
        # Loop through each possibility of k button presses
        for buttons_subset in combinations(machine.buttons, k):
            # print(f'{buttons_subset=}')
            machine.reset()
            # print(f'Before presses: {machine.current_lights}')
            for button in buttons_subset:
                # Press each button
                for light_idx in button:
                    machine.switch(light_idx)
                # Check if pattern matched
                # print(f'After presses: {machine.current_lights}')
                if all(machine.current_lights[i] == machine.lights_to_match[i] for i in range(num_lights)):
                    # print(f'Found match pressing {k} buttons: {buttons_subset}')
                    return k
    print('Found no combination of button presses.')
    return -1


def fewest_num_presses(machines: list[Machine]) -> int:
    """Find the fewest number of presses required for a list of machines."""
    return sum(min_number_button_presses(machine) for machine in machines)


if __name__ == "__main__":
    main()
