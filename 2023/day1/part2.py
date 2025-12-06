from part1 import find_calibration_value

file = open("day1/calibration.txt", "r")
lines = file.readlines()

words = {
    'zero': 0,
    'one': 1,
    'two': 2,
    'three': 3,
    'four': 4,
    'five': 5,
    'six': 6,
    'seven': 7,
    'eight': 8,
    'nine': 9
}

def insert_string_at_position(string: str, string_to_add: str, position: int) -> str:
    return string[:position] + string_to_add + string[position:]

def replace_first_last_words_with_nums(line: str) -> str:
    # list positions of string numbers in line
    # e.g. line = 'wone45two' => positions = [-1, 1, 6, ...]
    idxs_of_words_in_line = []
    for word, idx in words.items():
        idxs_of_words_in_line[idx] = line.find(word)
    
    # choose smallest and largest nums in position (avoid -1)
        first_word = 
        idx_of_first_word = max(idxs_of_words_in_line) if max(idxs_of_words_in_line) != -1 else None
        
        last_word = 
        idx_of_last_word = min(idxs_of_words_in_line) if min(idxs_of_words_in_line) != -1 else None

    # TODO: add the number equivalent of the words into the string
    try:
        line = insert_string_at_position(
            string=line,
            string_to_add=,
            position=idx_of_first_word
        )
        # line = line.replace(word, str(num))

    return line

total = 0
for line in lines:
    line = replace_first_last_words_with_nums(line)
    print(f'Value: {find_calibration_value(line)}')
    total += find_calibration_value(line)


print(total)