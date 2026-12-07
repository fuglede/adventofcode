from collections import defaultdict
from z3 import Solver, FreshReal

with open("input") as f:
    lines = f.read().strip().split("\n")

solver = Solver()
ps = defaultdict(lambda: (FreshReal(), FreshReal()))

for line in lines:
    match line.split():
        case [name, _, _, coord]:
            x, y = map(int, coord.split(","))
        case [name, _, coord, _, base]:
            dx, dy = map(int, coord.split(","))
            bx, by = ps[base]
            x, y = bx + dx, by + dy
        case [name, _, _, first, _, second]:
            ax, ay = ps[first]
            bx, by = ps[second]
            x, y = (ax + bx) / 2, (ay + by) / 2

    px, py = ps[name]
    solver.add(px == x, py == y)

solver.check()
model = solver.model()
for name in ("SHOVEL", "X"):
    print(*(model[coord] for coord in ps[name]))
