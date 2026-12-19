"""
Advent of Code 2026: Day 4
adventofcode.com/2026/day/4
"""
import os


def main():
    # Part 1
    barcodes = create_barcodes()
    num_instructions_required = 0
    for barcode in barcodes:
        num_instructions_required += find_instruction_length(barcode)
    print(f"Part 1: Total number of instructions required: {num_instructions_required}")

    # Part 2
    giant_barcode = "".join(barcodes)
    print(f"Part 2: Total number of instructions required: {find_instruction_length(giant_barcode)}")


def create_barcodes(test: bool = False) -> list[str]:
    """Create a list of barcodes from the input file."""
    this_folder = os.path.dirname(os.path.abspath(__file__))
    puzzle_input = os.path.join(this_folder, f"{"test_" if test else ""}input.txt")
    with open(puzzle_input, "r") as f:
        barcodes = [line.strip() for line in f.readlines()]
    return barcodes


def find_instruction_length(barcode: str) -> int:
    """Find the length of the instruction required to generate the given barcode."""
    instruction_length_not_found = True
    instruction_length = 0
    while instruction_length_not_found:
        instruction_length += 1
        # Split the barcode into segments of the current instruction length
        split_barcode = [
            barcode[i:i + instruction_length] for i in range(0, len(barcode), instruction_length)
        ]
        # Check if all segments are the same, up to "?" wildcard characters
        # e.g. "r?y" and "roy" are considered the same, but "r?y" and "g?y" are not
        if all(
            char1 == char2 or char1 == "?" or char2 == "?"
            for i in range(len(split_barcode) - 1)
            for char1, char2 in zip(split_barcode[i], split_barcode[i+1])
        ):
            return instruction_length


if __name__ == "__main__":
    main()
