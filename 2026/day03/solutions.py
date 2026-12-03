import numpy as np

with open("input") as f:
    data = f.read().strip().split("\n")

trees = {
    x + y * 1j for y, row in enumerate(data) for x, c in enumerate(row) if c == "#"
}

points = np.array([list(trees)])
diffs = points.T - points
is_square = (
    (diffs != 0)
    & np.isin(points + 1j * diffs, points)
    & np.isin(points + (1 + 1j) * diffs, points)
)
squares = diffs[is_square]

# Part 1
print(sum(s.imag == 0 for s in squares) // 2)

# Part 2
print(len(squares) // 4)
