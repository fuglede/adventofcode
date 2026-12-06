import re
import z3
import networkx as nx

with open("input") as f:
    lines = f.read().strip().split("\n")

G = nx.Graph()
for line in lines:
    u, *nbh = tuple(map(int, re.findall(r"\d+", line)))
    for v in nbh:
        G.add_edge(u, v)

# Part 1
corners = [v for v, d in G.degree() if d == 2]
print(
    next(
        v for v in G if len(set(nx.shortest_path_length(G, v, u) for u in corners)) == 1
    )
)

# Part 2
c = corners[0]
x2026, y2026, xc, yc = [z3.Int(name) for name in ("x2026", "y2026", "xc", "yc")]
solver = z3.Solver()

for v, x, y in ((2026, x2026, y2026), (c, xc, yc)):
    for u, xi, yi in ((1, 47, 30), (2, 29, 59), (3, 56, 35)):
        dist = nx.shortest_path_length(G, v, u)
        solver.add(z3.Abs(x - xi) + z3.Abs(y - yi) == dist)

dc = nx.shortest_path_length(G, 2026, c)
solver.add(z3.Abs(xc - x2026) + z3.Abs(yc - y2026) == dc)

solver.check()
model = solver.model()
print(model[x2026], model[y2026])

# Bonus: No other solution exists
solver.add(z3.Or(x2026 != model[x2026], y2026 != model[y2026]))
assert solver.check() == z3.unsat
