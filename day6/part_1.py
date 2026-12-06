from collections import defaultdict, deque
from helpers import get_input_from_url, test
from typing import List

INPUT_URL = "https://adventofcode.com/2026/day/6/input"

def part_1(instructions: 'List[str] | None'=None) -> int:
    """
    Return the id of the light at the center 
    of the grid formed by instructions.
    """
    if instructions is None:
        instructions = get_input_from_url(INPUT_URL).split("\n")

    adjList = defaultdict(list)
    for l in instructions:
        light_id, neighbours = l.split("-")

        for nei in neighbours.split(","):
            adjList[light_id].append(nei)
            adjList[nei].append(light_id)

    # n = length of side of the sqaure
    n = len(adjList)

    q = deque()
    for light, neighbours in adjList.items():
        if len(neighbours) == 2 or len(neighbours) == 3:
            q.append(light)

    visited = set()
    while q:
        light = q.popleft()
        visited.add(light)

        for nei in adjList[light]:
            if nei not in visited:
                q.append(nei)

    return int(light)

if __name__ == "__main__":
    TESTS = [
        [
           ["7-8",
            "6-9,8",
            "1-4,6",
            "5-7,6,2",
            "9-2,4",
            "3-1",
            "8-3",]
        ],
    ]

    EXPECTED = [6]
    test(part_1, TESTS, EXPECTED)
    print(part_1())