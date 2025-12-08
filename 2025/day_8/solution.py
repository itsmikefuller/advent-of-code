"""
Advent of Code 2025 - Day 8
Playground
"""

import os
DIRPATH = os.path.dirname(__file__)

from math import sqrt


def main():
    part_1()
    part_2()


"""
Equipped with a new understanding of teleporter maintenance, you confidently step onto
the repaired teleporter pad.

You rematerialize on an unfamiliar teleporter pad and find yourself in a vast underground
space which contains a giant playground!

Across the playground, a group of Elves are working on setting up an ambitious Christmas
decoration project. Through careful rigging, they have suspended a large number of small
electrical junction boxes.

Their plan is to connect the junction boxes with long strings of lights. Most of the
junction boxes don't provide electricity; however, when two junction boxes are connected
by a string of lights, electricity can pass between those two junction boxes.

The Elves are trying to figure out which junction boxes to connect so that electricity
can reach every junction box. They even have a list of all of the junction boxes'
positions in 3D space (your puzzle input).

For example:

162,817,812
57,618,57
906,360,560
592,479,940
352,342,300
466,668,158
542,29,236
431,825,988
739,650,466
52,470,668
216,146,977
819,987,18
117,168,530
805,96,715
346,949,466
970,615,88
941,993,340
862,61,35
984,92,344
425,690,689

This list describes the position of 20 junction boxes, one per line. Each position is
given as X,Y,Z coordinates. So, the first junction box in the list is at X=162, Y=817,
Z=812.

To save on string lights, the Elves would like to focus on connecting pairs of junction
boxes that are as close together as possible according to straight-line distance. In
this example, the two junction boxes which are closest together are 162,817,812 and
425,690,689.

By connecting these two junction boxes together, because electricity can flow between
them, they become part of the same circuit. After connecting them, there is a single
circuit which contains two junction boxes, and the remaining 18 junction boxes remain
in their own individual circuits.

Now, the two junction boxes which are closest together but aren't already directly
connected are 162,817,812 and 431,825,988. After connecting them, since 162,817,812 is
already connected to another junction box, there is now a single circuit which contains
three junction boxes and an additional 17 circuits which contain one junction box each.

The next two junction boxes to connect are 906,360,560 and 805,96,715. After connecting
them, there is a circuit containing 3 junction boxes, a circuit containing 2 junction
boxes, and 15 circuits which contain one junction box each.

The next two junction boxes are 431,825,988 and 425,690,689. Because these two junction
boxes were already in the same circuit, nothing happens!

This process continues for a while, and the Elves are concerned that they don't have
enough extension cables for all these circuits. They would like to know how big the
circuits will be.

After making the ten shortest connections, there are 11 circuits: one circuit which
contains 5 junction boxes, one circuit which contains 4 junction boxes, two circuits
which contain 2 junction boxes each, and seven circuits which each contain a single
junction box. Multiplying together the sizes of the three largest circuits (5, 4, and
one of the circuits of size 2) produces 40.

Your list contains many junction boxes; connect together the 1000 pairs of junction
boxes which are closest together. Afterward, what do you get if you multiply together
the sizes of the three largest circuits?
"""

class JunctionBox:
    """Class representing a junction box."""
    def __init__(self, position):
        self.position = position
        self.connections = set()

    def __repr__(self):
        return f"JB{self.position}"

    def connect(self, other: 'JunctionBox'):
        """Connect JunctionBoxes together."""
        self.connections.add(other)
        other.connections.add(self)

    def circuit_size(self):
        """Return circuit size: number of connections + ."""
        return len(self.connections) + 1


def part_1(num_connections: int = 1000, input_file: str = "input.txt"):
    junction_boxes: list[JunctionBox] = load_junction_boxes(os.path.join(DIRPATH, input_file))
    
    # Build map of connection lengths
    print("Building map of connection lengths...")
    connection_lengths: dict[tuple[JunctionBox, JunctionBox], float] = {}
    for idx1, jb1 in enumerate(junction_boxes[:-1]):
        for _, jb2 in enumerate(junction_boxes[idx1+1:]):
            connection_lengths[(jb1, jb2)] = distance(jb1, jb2)
    print("[DONE]")
    
    # Create generator of closest pairs
    def sorted_pairs_by_distance(connection_lengths):
        for pair in sorted(connection_lengths, key=lambda x: connection_lengths[x]):
            yield pair
    sorted_jbs = sorted_pairs_by_distance(connection_lengths)

    # Connect closest boxes
    print("Connecting JunctionBoxes...")
    completed_connections = 0
    while completed_connections < num_connections:
        jb1, jb2 = next(sorted_jbs) # get next closest JunctionBoxes
        if jb2 not in jb1.connections:
            jb1.connect(jb2)
            completed_connections += 1
    print("[DONE]")

    # Compare all circuits
    print("Finding circuits...")
    circuits = set()
    visited = set()
    for jb in junction_boxes:
        if jb not in visited:
            circuit = find_circuit(jb)
            visited |= circuit # in-place union: add all JunctionBoxes in the circuit to visited
            circuits.add(frozenset(circuit))
    print("[DONE]")

    for circuit in sorted(circuits, key=len, reverse=True):
        print(f"Circuit (length = {len(circuit)}): {circuit}")


def load_junction_boxes(filepath: str) -> list[JunctionBox]:
    """Load input file into a list of JunctionBoxes, e.g. [JB(1, 2, 3), JB(4, 5, 6), ...]."""
    with open(filepath, 'r') as f:
        lines = [line.replace('\n','') for line in f.readlines()]
    junction_boxes = []
    for line in lines:
        position_str = line.split(",")
        position_int = tuple(int(coord) for coord in position_str)
        junction_boxes.append(JunctionBox(position_int))
    return junction_boxes


def find_circuit(box: JunctionBox) -> set[JunctionBox]:
    """Return the set representing the circuit (all JunctionBoxes) connected to a given JunctionBox using BFS."""
    circuit = set()
    queue = [box]
    while queue:
        jb = queue.pop(0) # 
        if jb in circuit:
            continue
        circuit.add(jb)
        for connection in jb.connections:
            if connection not in circuit:
                queue.append(connection)
    return circuit


def distance(box1: JunctionBox, box2: JunctionBox) -> float:
    """Return the Euclidean distance between two JunctionBoxes."""
    return sqrt(
        sum(((xi - yi) ** 2) for xi, yi in zip(box1.position, box2.position))
    )


"""
The Elves were right; they definitely don't have enough extension cables. You'll need to keep
connecting junction boxes together until they're all in one large circuit.

Continuing the above example, the first connection which causes all of the junction boxes to
form a single circuit is between the junction boxes at 216,146,977 and 117,168,530. The Elves
need to know how far those junction boxes are from the wall so they can pick the right extension
cable; multiplying the X coordinates of those two junction boxes (216 and 117) produces 25272.

Continue connecting the closest unconnected pairs of junction boxes together until they're all
in the same circuit. What do you get if you multiply together the X coordinates of the last two
junction boxes you need to connect?
"""

def part_2():
    pass

if __name__ == "__main__":
    main()
