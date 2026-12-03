from collections import Counter
import math

file_path = "input.txt"

with open(file_path, "r") as file:
    counts = Counter(int(line) for line in file if line.strip())

bottom_three = [num for num, _ in counts.most_common()[-3:]]

print(math.prod(bottom_three))
