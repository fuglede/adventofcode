from collections import Counter

with open("input") as f:
    lines = f.read().strip().split("\n")

ids = map(int, lines)
top = Counter(ids).most_common()

# Part 1
print(top[0][0] * top[1][0] * top[2][0])

# Part 2
print(top[-1][0] * top[-2][0] * top[-3][0])
