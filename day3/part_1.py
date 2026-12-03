from helpers import get_input_from_url
from typing import List

INPUT_URL = "https://adventofcode.com/2026/day/3/input"

def part_1(grid: 'List[str] | None'=None) -> int:
    if grid is None:
        grid = get_input_from_url(INPUT_URL).strip().split("\n")

    points_by_r: dict[int, set] = {}
    seen = set()

    rows, cols = len(grid), len(grid[0])
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == ".":
                continue

            if r not in points_by_r:
                points_by_r[r] = []

            points_by_r[r].append((r, c))
            seen.add((r, c))

    res = 0

    # find squares for every point
    for pts in points_by_r.values():
        m = len(pts)

        # all points in pts have the same r
        for i, pt in enumerate(pts):
            r_i, c_i = pt
            for j in range(i + 1, m):
                _, c_j = pts[j]

                length = abs(c_j - c_i)
                if (r_i + length, c_i) in seen and (r_i + length, c_j) in seen:
                    res += 1

    return res

print(part_1())
    