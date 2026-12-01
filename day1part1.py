from pathlib import Path
from collections import defaultdict
from math import prod

input_path = Path(__file__).with_name("day1part1input.txt")

with input_path.open(encoding="utf-8") as file:
    input = [int(line.strip()) for line in file if line.strip()]

counter = defaultdict(int)

for n in input:
    counter[n] += 1

sorted_counts_desc = sorted(counter.items(), key=lambda item: item[1], reverse=True)
print(sorted_counts_desc)
print(prod(sorted_counts_desc[i][0] for i in range(3)))

sorted_counts_asc = sorted(counter.items(), key=lambda item: item[1], reverse=False)
print(sorted_counts_asc)
print(prod(sorted_counts_asc[i][0] for i in range(3)))