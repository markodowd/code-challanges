distances = {
    "r": {"o": 1, "y": 2, "g": 3, "b": 4, "v": 5},
    "o": {"y": 1, "g": 2, "b": 3, "v": 4, "r": 5},
    "y": {"g": 1, "b": 2, "v": 3, "r": 4, "o": 5},
    "g": {"b": 1, "v": 2, "r": 3, "o": 4, "y": 5},
    "b": {"v": 1, "r": 2, "o": 3, "y": 4, "g": 5},
    "v": {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5},
}

file_path = "input.txt"

distance = 0
prev_char = "r"

with open(file_path, "r") as file:
    line = file.readline().strip()

for char in line:
    if char == prev_char:
        distance += 6
    else:
        distance += distances[prev_char][char]

    prev_char = char


print(distance)
