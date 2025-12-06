file = open("day1/calibration.txt", "r")
lines = file.readlines()


def find_calibration_value(line: str) -> int:
    # find first num
    for char in line:
        if char.isdigit():
            left_value = char
            break
    
    # find last num
    reversed_line = line[::-1]
    for char in reversed_line:
        if char.isdigit():
            right_value = char
            break
    
    return int(left_value + right_value)
    

total = 0
for line in lines:
    total += find_calibration_value(line)


print(total)