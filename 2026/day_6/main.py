"""
Advent of Code 2026: Day 6
adventofcode.com/2026/day/6

Learning outcomes: graphs (BFS)
"""
from math import sqrt
from collections import deque
import os


def main(test: bool = False):
    adjacency_list = create_adjacency_list(test)
    undirected_adjacency_list = create_undirected_adjacency_list(adjacency_list)

    # Part 1 - find middle number
    while len(undirected_adjacency_list) > 1:
        grid_size = int(sqrt(len(undirected_adjacency_list)))
        print(f"Current size of grid: {grid_size}")
        grid_borders = [
            num 
            for num, connections in undirected_adjacency_list.items() 
            if len(connections) in (2, 3)
        ]
        # print(grid_borders)

        # Part 2 helpers
        if 1 in grid_borders:
            print(f"Found 1 in grid borders of level {grid_size}")
        if 2 in grid_borders:
            print(f"Found 2 in grid borders of level {grid_size}")
        if 3 in grid_borders:
            print(f"Found 3 in grid borders of level {grid_size}")
        if 2026 in grid_borders:
            print(f"Found 2026 in grid borders of level {grid_size}")
        
        undirected_adjacency_list = remove_grid_borders_from_adjacency_list(
            adjacency_list=undirected_adjacency_list, 
            remove=grid_borders
        )
    print(f"Middle number: {undirected_adjacency_list}")

    # Part 2 - find coordinates of 2026
    # Reset adjacency list
    undirected_adjacency_list = create_undirected_adjacency_list(adjacency_list)
    
    # BFS function to find the shortest path between two nodes in a graph
    def bfs(graph, node, target):
        # These lists should not be global. At each call of BFS, they should reset
        visited = {}  # Use a dict so you can store where the visit came from
        queue = deque()    # Use a deque to not lose efficiency with pop(0)

        visited[node] = None
        queue.append(node)
        
        while queue:
            m = queue.popleft() 
            if m == target:  # Bingo!
                # Extract path from visited information
                path = []
                while m:
                    path.append(m)
                    m = visited[m]  # Walk back
                return path[::-1]  # Reverse it
            for neighbour in graph[m]:
                if neighbour not in visited:
                    visited[neighbour] = m  # Remember where we came from
                    queue.append(neighbour)

    # Show the path from 2026 to 1, 2, and 3
    def path_from_2026_to_target(target):
        path = bfs(undirected_adjacency_list, 2026, target)
        print(f"Length of path from 2026 to {target}: {len(path) - 1}")
        print(path)  # Subtract 1 to get the number of edges
    path_from_2026_to_target(1)
    path_from_2026_to_target(2)
    path_from_2026_to_target(3)

    # Sketch of grid for visualisation (see images)
    print("Location of 2026: (41, 37)")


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
