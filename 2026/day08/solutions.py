from math import isqrt

seed = "kpscdgjf"
start = 1449
length = 16


def letter(i):
    seed_length = len(seed)
    while i >= seed_length:
        offset = i - seed_length
        # Find the largest 𝑛 such that 𝑛(𝑛 + 1)/2 ≤ offset:
        # 𝑛(𝑛 + 1)/2 = offset ⇒ (2𝑛 + 1)² = 8 offset + 1
        n = (isqrt(8 * offset + 1) - 1) // 2
        block_start = n * (n + 1) // 2
        within_block = offset - block_start
        i = 2 * n - within_block
    return seed[i]


for pass_start in start, start + 100000000000000:
    print("".join(map(letter, range(pass_start - 1, pass_start + length - 1))))
