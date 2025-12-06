"""
Advent of Code 2025 - Day 5
Cafeteria
"""

import os
DIRPATH = os.path.dirname(__file__)


def main():
    fresh_ingredient_id_ranges, available_ingredient_ids = load_input()
    fresh_id_ranges: list[list[int]] = parse_fresh_id_ranges(fresh_ingredient_id_ranges)
    available_ids: set[int] = set(int(id) for id in available_ingredient_ids)
    part_1(fresh_id_ranges, available_ids)
    part_2(fresh_id_ranges)

def load_input(filepath: str = os.path.join(DIRPATH, "input.txt")):
    """Load fresh ingredient ID ranges and available ingredient IDS."""
    with open(filepath, 'r') as f:
        lines = [line.replace('\n','') for line in f.readlines()]
        space_idx = lines.index("")
        fresh_ingredient_id_ranges = lines[:space_idx]
        available_ingredient_ids = lines[space_idx+1:]
    return fresh_ingredient_id_ranges, available_ingredient_ids

"""
As the forklifts break through the wall, the Elves are delighted to discover that
there was a cafeteria on the other side after all.

You can hear a commotion coming from the kitchen. "At this rate, we won't have any
time left to put the wreaths up in the dining hall!" Resolute in your quest, you
investigate.

"If only we hadn't switched to the new inventory management system right before
Christmas!" another Elf exclaims. You ask what's going on.

The Elves in the kitchen explain the situation: because of their complicated new
inventory management system, they can't figure out which of their ingredients are
fresh and which are spoiled. When you ask how it works, they give you a copy of
their database (your puzzle input).

The database operates on ingredient IDs. It consists of a list of fresh ingredient
ID ranges, a blank line, and a list of available ingredient IDs. For example:

3-5
10-14
16-20
12-18

1
5
8
11
17
32
The fresh ID ranges are inclusive: the range 3-5 means that ingredient IDs 3, 4,
and 5 are all fresh. The ranges can also overlap; an ingredient ID is fresh if it
is in any range.

The Elves are trying to determine which of the available ingredient IDs are fresh.
In this example, this is done as follows:

Ingredient ID 1 is spoiled because it does not fall into any range.
Ingredient ID 5 is fresh because it falls into range 3-5.
Ingredient ID 8 is spoiled.
Ingredient ID 11 is fresh because it falls into range 10-14.
Ingredient ID 17 is fresh because it falls into range 16-20 as well as range 12-18.
Ingredient ID 32 is spoiled.
So, in this example, 3 of the available ingredient IDs are fresh.

Process the database file from the new inventory management system. How many of the
available ingredient IDs are fresh?
"""

def part_1(fresh_id_ranges: list[list[int]], available_ids: set[int]):
    num_fresh_ids = 0
    print(f"Available ingredient IDs: {available_ids}")
    for available_id in available_ids:
        for range in fresh_id_ranges:
            lower_bound, upper_bound = range
            if (available_id >= lower_bound and available_id <= upper_bound):
                num_fresh_ids += 1
                break
    print(f"Number of fresh IDs: {num_fresh_ids}")


def parse_fresh_id_ranges(id_ranges: list[str]) -> list[list[int]]:
    """Return a list of fresh ID ranges, e.g. [[3, 5], [10, 14], [16, 20], [12, 18]]."""
    fresh_id_ranges = []
    for id_range in id_ranges:
        print(f"  ID range: {id_range}")
        lower_bound, upper_bound = id_range.split("-")
        fresh_id_ranges.append([int(lower_bound), int(upper_bound)])
    print(f"Fresh IDs: {fresh_id_ranges}")
    return fresh_id_ranges

"""
The Elves start bringing their spoiled inventory to the trash chute at the back of
the kitchen.

So that they can stop bugging you when they get new inventory, the Elves would like
to know all of the IDs that the fresh ingredient ID ranges consider to be fresh. An
ingredient ID is still considered fresh if it is in any range.

Now, the second section of the database (the available ingredient IDs) is irrelevant.
Here are the fresh ingredient ID ranges from the above example:

3-5
10-14
16-20
12-18
The ingredient IDs that these ranges consider to be fresh are 3, 4, 5, 10, 11, 12, 13,
14, 15, 16, 17, 18, 19, and 20. So, in this example, the fresh ingredient ID ranges
consider a total of 14 ingredient IDs to be fresh.

Process the database file again. How many ingredient IDs are considered to be fresh
according to the fresh ingredient ID ranges?
"""

def part_2(fresh_id_ranges: list[list[int]]):
    """Count the number of IDs considered to be fresh."""
    num_fresh_ids = 0
    num_ranges_changed = True
    # Merge ranges as much as possible
    while num_ranges_changed:
        num_ranges_before = len(fresh_id_ranges)
        fresh_id_ranges = merge_ranges(fresh_id_ranges)
        fresh_id_ranges = merge_ranges(fresh_id_ranges[::-1]) # pass through list backwards
        num_ranges_after = len(fresh_id_ranges)
        num_ranges_changed: bool = (num_ranges_after != num_ranges_before)
    # Sort by lower bound
    fresh_id_ranges = sorted(fresh_id_ranges, key = lambda x: x[0])
    print("Final merged fresh ID ranges:")
    for range in fresh_id_ranges:
        print(f"{range}")
    # Count number of fresh IDs
    for range in fresh_id_ranges:
        lower_bound, upper_bound = range
        num_fresh_ids += (upper_bound - lower_bound + 1)
    print(f"Number of fresh IDs: {num_fresh_ids}") # 346240317247002


def merge_ranges(fresh_id_ranges: list[list[int]]) -> list[list[int]]:
    """Pass through list of ranges once, merging ranges that overlap.
    
    For example: fresh_id_ranges = [[3, 5], [10, 14], [16, 20], [12, 18]]
    Returns: [[3, 5], [10, 18], [16, 20]]
    """
    considered_fresh_id_ranges = []
    for range in fresh_id_ranges:
        range_merged = False
        lower_bound, upper_bound = range
        # Loop through previously considered ranges
        for cr_idx, considered_range in enumerate(considered_fresh_id_ranges):
            considered_range_lb, considered_range_ub = considered_range
            # Lower bound is in a previously considered range: merge ranges together
            if lower_bound >= considered_range_lb and lower_bound <= considered_range_ub:
                considered_fresh_id_ranges[cr_idx] = [considered_range_lb, max(upper_bound, considered_range_ub)]
                range_merged = True
                break
            # Upper bound is in a previously considered range: merge ranges together
            if upper_bound <= considered_range_ub and upper_bound >= considered_range_lb:
                considered_fresh_id_ranges[cr_idx] = [min(lower_bound, considered_range_lb), considered_range_ub]
                range_merged = True
                break
        if not range_merged:
            considered_fresh_id_ranges.append(range)
    return considered_fresh_id_ranges


if __name__ == "__main__":
    main()
