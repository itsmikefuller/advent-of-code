"""
Advent of Code 2026: Day 7
adventofcode.com/2026/day/7
"""
import os


def main(test: bool = False):
    instructions = create_instructions(test)

    # Make coordinates map
    coordinates_map = get_immediately_known_coordinates(instructions)
    coordinate_map_size_increased = True
    while coordinate_map_size_increased:
        coordinate_map_size_before = len(coordinates_map)
        coordinates_map |= find_new_coordinates(coordinates_map, instructions)
        coordinate_map_size_after = len(coordinates_map)
        coordinate_map_size_increased = (coordinate_map_size_after > coordinate_map_size_before)
    
    # Part 1 - find SHOVEL coordinates
    print(coordinates_map["SHOVEL"])

    # Part 2 - find X coordinates
    # for k, v in sorted(coordinates_map.items()):
    #     print(k, v)
    print(coordinates_map["X"])


def create_instructions(test: bool = False) -> list[str]:
    """Create a list of instructions from the input file."""
    this_folder = os.path.dirname(os.path.abspath(__file__))
    puzzle_input = os.path.join(this_folder, f"{"test_" if test else ""}input.txt")
    with open(puzzle_input, "r") as f:
        return [line.strip() for line in f.readlines()]


def get_immediately_known_coordinates(instructions: list[str]) -> dict[str, tuple[int, int]]:
    known_coordinates = {}
    for instruction in instructions:
        if "is at" in instruction:
            node, coord = instruction.split(" is at ")
            known_coordinates[node] = (int(coord.split(",")[0]), int(coord.split(",")[1]))
    return known_coordinates


def find_new_coordinates(coordinates_map, instructions) -> dict[str, tuple[int, int]]:
    """Use the given coordinates map and instructions to find new coordinates."""
    distance_from_coordinates = {}
    between_coordinates = {}
    for instruction in instructions:
        distance_from_coordinates |= update_distance_from_coordinates(coordinates_map, instruction)
        between_coordinates |= update_between_coordinates(coordinates_map, instruction)
    return distance_from_coordinates | between_coordinates


def update_distance_from_coordinates(coordinates_map, instruction) -> dict[str, tuple[int, int]]:
    """Use the given coordinates map and a single instruction to find new coordinates
    if provided a 'distance from'-type instruction."""
    if "from" in instruction:
        to_node, from_node = instruction.split(" from ")[0].split(" is ")[0], instruction.split(" from ")[1]
        if to_node in coordinates_map or from_node in coordinates_map:
            distance = instruction.split(" from ")[0].split(" is ")[1]
            distance_x, distance_y = (int(num) for num in distance.split(","))
            if to_node not in coordinates_map:
                return {
                    to_node: (
                        coordinates_map[from_node][0] + distance_x,
                        coordinates_map[from_node][1] + distance_y
                    )
                }
            else:
                return {
                    from_node: (
                        coordinates_map[to_node][0] - distance_x,
                        coordinates_map[to_node][1] - distance_y
                    )
                }
    return {}


def update_between_coordinates(coordinates_map, instruction) -> dict[str, tuple[int, int]]:
    """Use the given coordinates map and a single instruction to find new coordinates 
    if provided a 'between'-type instruction."""
    if "between" in instruction:
        middle_node = instruction.split(" is between ")[0]
        between_node_1, between_node_2 = instruction.split(" is between ")[1].split(" and ")
        if (
            (between_node_1 in coordinates_map and middle_node in coordinates_map)
            or (between_node_2 in coordinates_map and middle_node in coordinates_map)
            or (between_node_1 in coordinates_map and between_node_2 in coordinates_map)
        ):
            if middle_node not in coordinates_map:
                return {
                    middle_node: (
                        (coordinates_map[between_node_1][0] + coordinates_map[between_node_2][0]) / 2,
                        (coordinates_map[between_node_1][1] + coordinates_map[between_node_2][1]) / 2
                    )
                }
            elif between_node_1 not in coordinates_map:
                return {
                    between_node_1: (
                        2 * coordinates_map[middle_node][0] - coordinates_map[between_node_2][0],
                        2 * coordinates_map[middle_node][1] - coordinates_map[between_node_2][1]
                    )
                }
            elif between_node_2 not in coordinates_map:
                return {
                    between_node_2: (
                        2 * coordinates_map[middle_node][0] - coordinates_map[between_node_1][0],
                        2 * coordinates_map[middle_node][1] - coordinates_map[between_node_1][1]
                    )
                }
    return {}


if __name__ == "__main__":
    main()
