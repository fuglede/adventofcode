from itertools import pairwise

with open("input") as f:
    program = f.read().strip()

dist_to_r = ["rvbgyo".index(c) for c in program]


def total_dist(steps):
    return sum((prev - this) % 6 or 6 for prev, this in pairwise([0] + steps))


# Part 1
print(total_dist(dist_to_r))

# Part 2
print(total_dist(sorted(dist_to_r)))
