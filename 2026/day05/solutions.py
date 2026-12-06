from functools import reduce
from itertools import product

methods = [
    lambda num: int(str(num).replace("1", "9")),
    lambda num: int(oct(num)[2:]),
    lambda num: num * 9,
    lambda num: 3 if num == 0 else int(str(num) + "3"),
    lambda num: int(str(num).replace("0", "9")),
    lambda num: 0 if num < 10 else int(str(num)[:-1]),
    lambda num: num // 2,
    lambda num: num * 8,
    lambda num: 7 if num == 0 else int(str(num) + "7"),
]


def compose(*fs):
    return reduce(lambda g, f: lambda a: f(g(a)), fs)


# Part 1
print(
    sum({compose(*meth)(0) for i in range(1, 4) for meth in product(methods, repeat=i)})
)


# Part 2
seen = {0}
while new := {meth(x) for x in seen for meth in methods if meth(x) < 10000} - seen:
    seen |= new

print(sum(seen))
