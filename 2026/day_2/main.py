"""
Advent of Code 2026: Day 2
adventofcode.com/2026/day/2
"""
from functools import cache
from collections import Counter

PROGRAM = "yyyyrooroogoyorgvgggvryrrrgoggrrgrrgvrgryrgyryvgyoyyvvooggoryyvvgggvyyyyyrgvroyorrrggrrryrggrygrrorgrggrgrvgrvyvogyrrvvoyrorgyrryrooroogyvrvogvrvryvyvroroorggoyoyoygrvyvrvgyggoggrgyoggyooyryvvygyovorrryvyygyvggrggrrgyggvvrrrgrgyyrogyvovgrrrrggrggoyyrgryrrgrrryyygvrgvvovovyyovrgyoyrrvrgrvrrrrrrorgyrvvrggryrryvgvrgyrvgrvoyovyvgrorrygrrvrovgyrvorovvggyrgovyryvryyyyrrgovrygovvgorvgoryrrygooygvgyrgyvgryyovrryyrvooogrrgygogyrvyvrrgrvrgvrrgrgryyyyroyrvvvorggovyyyrorrvgygggrvryyyoyrggrrrvrgvroyggrrgvororyryooroygyroovyyrvyvyyrrgvvggoyrooyogoyyoyrryrorrrgrgvgvgyogvgorvrvyrgooyyoyyrgyyygrvryrrvgvrrggyvrrvrvgoyyyvgoyvoyryyovrryyyovvvygoggvoygyoovoyoyyovrgrrvrgggrygggvyvvygvgrgvgroygyoyyrrorrroroyoygvvgrrgoyyryvvgyvrovgrogyvryrovovvyorgygvyrvvgryygyygoygryroryyrgovyvvvgroggrygyryyyyygygyyvyorgryyrvggrorgyvoggyrgrrrggyovgvvgyyyyogyroygygvryyrygyrovrryooovygvgryrgrroyyrggvggrgrgvgryroyvgoyvrgyroyygyggrryygrorygrgyorvgoogyyvgggrvrrrrrvvygvryyrryggryogyyrygygyvoyvvvvoggoggryryyrvyrygrorrryyrrrogggyyogyrgvyyryyvryryrryyvgrgvvovorrrgyrgygrvygryyrorvgoryrovyrgryrooorrygvgyggr"

WAYPOINTS = "roygbv"


def main():
    # Part 1
    total_steps = 0
    start = WAYPOINTS[0]
    for char in PROGRAM:
        total_steps += calculate_steps(start, char)
        start = char
    print(f"Total steps travelled: {total_steps}")

    # Part 2
    total_steps = 0
    start = WAYPOINTS[0]
    steps_available = Counter(PROGRAM)
    while steps_available:
        char = max(steps_available, key=lambda x: calculate_steps(start, x))
        total_steps += calculate_steps(start, char)
        start = char
        steps_available[char] -= 1
        if steps_available[char] == 0:
            del steps_available[char]
    print(f"Total steps travelled: {total_steps}")


@cache
def calculate_steps(from_node: str, to_node: str) -> int:
    from_position = WAYPOINTS.find(from_node)
    to_position = WAYPOINTS.find(to_node)
    return (to_position - from_position) if to_position > from_position else (6 + to_position - from_position)


if __name__ == "__main__":
    main()
