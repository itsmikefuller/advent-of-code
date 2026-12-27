"""Advent of Code 2026: Day 8
adventofcode.com/2026/day/8
"""

PARAMS = {
    "seed": "rdjqmwtp",
    "password_start": 1672,
    "password_length": 16
}

TEST_PARAMS = {
    "seed": "abcde",
    "password_start": 60,
    "password_length": 8
}


def algorithm(seed: str, password_start: int, password_length: int, add_100_tn: bool = False) -> str:
    """Run the algorithm on the given seed and parameters."""
    string_length_required = password_start + (100_000_000_000_000 if add_100_tn else 0) + password_length - 1
    string_length_reached = False
    step = 0
    current_string = seed
    while not string_length_reached:
        copy_letters = current_string[step:2*step+1]
        current_string += copy_letters[::-1]
        print(current_string)
        string_length_reached = (len(current_string) >= string_length_required)
        step += 1
    password = current_string[password_start-1:password_start+password_length-1]
    print(f"Password: {password}")


if __name__ == "__main__":
    # Part 1
    algorithm(**TEST_PARAMS)
    algorithm(**PARAMS)

    # Part 2
    algorithm(**TEST_PARAMS, add_100_tn=True)
