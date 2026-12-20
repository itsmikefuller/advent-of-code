"""
Advent of Code 2026: Day 6
adventofcode.com/2026/day/6

Learning outcomes: graphs (BFS)
"""
import os


def main(test: bool = False):
    adjacency_list = create_adjacency_list(test)
    undirected_adjacency_list = create_undirected_adjacency_list(adjacency_list)

    # Part 1 - find middle number
    while len(undirected_adjacency_list) > 1:
        print(f"Current size of grid: {len(undirected_adjacency_list)}")
        grid_borders = [
            num 
            for num, connections in undirected_adjacency_list.items() 
            if len(connections) in (2, 3)
        ]
        print(grid_borders)
        undirected_adjacency_list = remove_grid_borders_from_adjacency_list(
            adjacency_list=undirected_adjacency_list, 
            remove=grid_borders
        )
    print(f"Middle number: {undirected_adjacency_list}")

    # Part 2 - find coordinates of 2026
    # TODO
    

def create_adjacency_list(test: bool = False) -> dict[int, list[int]]:
    """Create an adjacency list from instructions within the input file.
    
    Keys are the source nodes, and values are parsed lists of target nodes 
    as in the instruction input.
    """
    this_folder = os.path.dirname(os.path.abspath(__file__))
    puzzle_input = os.path.join(this_folder, f"{"test_" if test else ""}input.txt")
    with open(puzzle_input, "r") as f:
        return {
            int(line.split("-")[0]): [int(num) for num in line.split("-")[1].strip().split(",")]
            for line in f.readlines()
        }


def create_undirected_adjacency_list(adjacency_list: dict[int, list[int]]) -> dict[int, list[int]]:
    """Create an undirected adjacency list from a directed one."""
    undirected = {node: [] for node in adjacency_list}
    for source, targets in adjacency_list.items():
        for target in targets:
            undirected[source].append(target)
            if target not in undirected:
                undirected[target] = [source]
            else:
                undirected[target].append(source)
    return {
        source: sorted(undirected[source]) 
        for source in sorted(undirected)
    }


def remove_grid_borders_from_adjacency_list(adjacency_list: dict[int, list[int]], remove: list[int]) -> dict[int, list[int]]:
    """Remove a given list of numbers from an adjacency list."""
    cleansed_adjacency_list = {}
    for source, target in adjacency_list.items():
        if source in remove:
            continue
        cleansed_adjacency_list[source] = [num for num in target if num not in remove]
    return cleansed_adjacency_list


if __name__ == "__main__":
    main()
