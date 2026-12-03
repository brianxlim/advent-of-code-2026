from collections import defaultdict
from helpers import get_input_from_url, test
from typing import List

INPUT_URL = "https://adventofcode.com/2026/day/3/input"

def part_2(grid: 'List[str] | None'=None) -> int:
    if grid is None:
        grid = get_input_from_url(INPUT_URL).strip().split("\n")

    rows, cols = len(grid), len(grid[0])
    points = []

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == ".":
                continue

            points.append((r, c))

    n = len(points)
    diagonals = defaultdict(list)

    for i, p1 in enumerate(points):
        x1, y1 = p1

        for j in range(i + 1, n):
            x2, y2 = points[j]
            cx, cy = x1 + x2, y1 + y2
            r_sq = (x2 - x1) ** 2 + (y2 - y1) ** 2
            diagonals[(cx, cy, r_sq)].append((p1, points[j]))

    ans = 0
    for pairs in diagonals.values():
        for i, (a, b) in enumerate(pairs):
            for c, d in pairs[i + 1:]:
                # same center + same length + perpendicular diagonals = square
                # dot product formula
                if (a[0] - b[0]) * (c[0] - d[0]) + (a[1] - b[1]) * (c[1] - d[1]) == 0:
                    ans += 1

    return ans


if __name__ == "__main__":
    TESTS = [
        [[
            "#...#",
            ".....",
            ".....",
            ".....",
            "#...#",
        ]],
        [[
            ".#...",
            "....#",
            ".....",
            "#....",
            "...#.",
        ]],
        [[
            "..#..",
            ".....",
            "#...#",
            ".....",
            "..#..",
        ]],
        [[
            "....#..",
            ".......",
            "#......",
            ".......",
            "......#",
            ".......",
            "..#....",
        ]],
        [[
            "#..#..#",
            ".......",
            ".......",
            "#..#..#",
            ".......",
            ".......",
            "#..#..#",
        ]],
        [[
            "..#....",
            "....#..",
            ".#....#",
            "...#...",
            "#....#.",
            "..#....",
            "....#..",
        ]],
        [[
            "#.###",
            ".##.#",
            "##.##",
            ".#.#.",
            ".##.#",
        ]],
        [[
            "#######",
            "#######",
            "#######",
            "#######",
            "#######",
            "#######",
            "#######",
        ]],
    ]
    EXPECTED = [1, 1, 1, 1, 6, 6, 5, 196]
    test(part_2, TESTS, EXPECTED, "day 3")
    print(part_2())
