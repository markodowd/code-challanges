file_path = "input.txt"

with open(file_path, "r") as file:
    line = file.readline().strip()

WRAP_AROUND_DISTANCE = 6
GROUPS_OF_CHARS_LEN = 5

total_distance = (WRAP_AROUND_DISTANCE * len(line)) - GROUPS_OF_CHARS_LEN

print(total_distance)
