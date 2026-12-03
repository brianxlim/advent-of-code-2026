import os
from collections import Counter
from dotenv import load_dotenv
from heapq import heapify, heappop
from functools import reduce
from typing import List
from helpers import get_input_from_url

load_dotenv()

INPUT_URL="https://adventofcode.com/2026/day/1/input"

def top_k(k: int, descending: 'bool | None'=True) -> List[int]:
    if k <= 0:
        return []

    input = get_input_from_url(INPUT_URL)
    input = list(input.text.split("\n"))

    # tiebreak on id
    if descending:
        id_count = [(-count, int(id)) for id, count in Counter(input).items() if id.isdigit()]
    else:
        id_count = [(count, int(id)) for id, count in Counter(input).items() if id.isdigit()]

    heapify(id_count)

    res = []
    for _ in range(k):
        res.append(heappop(id_count)[1])

    return res

# ==== Part 1 ====
res = top_k(3)
print(f'Top 3 most common: {res}')
print(f'Product: {reduce(lambda a, b: a * b, res)}')

# ==== Part 2 ====
res = top_k(3, descending=False)
print(f'Top 3 least common: {res}')
print(f'Product: {reduce(lambda a, b: a * b, res)}')
