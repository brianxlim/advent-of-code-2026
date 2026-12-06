from collections import defaultdict
from helpers import get_input_from_url, test
from typing import List

INPUT_URL = "https://adventofcode.com/2026/day/6/input"

ANCHORS = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}

def part_2(
    instructions: 'List[str] | None'=None,
    anchors: dict=ANCHORS,
    target: str="2026",
) -> List[int]:
    """
    Return the coordinates of the target light (2026 by default) once the grid
    is oriented so the anchor lights sit at their given coordinates.
    """
    if instructions is None:
        instructions = get_input_from_url(INPUT_URL).split("\n")

    adjList = defaultdict(set)
    for l in instructions:
        light_id, neighbours = l.split("-")

        for nei in neighbours.split(","):
            adjList[light_id].add(nei)
            adjList[nei].add(light_id)

    # fix one corner and its neighbours
    coordinates = {}
    lights = {}
    for light, neighbours in adjList.items():
        if len(neighbours) == 2:
            coordinates[(0, 0)] = light
            lights[light] = (0, 0)
            break

    a, b = adjList[light]
    coordinates[(1,0)] = a
    coordinates[(0,1)] = b
    lights[a] = (1,0)
    lights[b] = (0,1)

    # n = length of side of square
    n = int(len(adjList)**0.5)

    for r in range(n):
        for c in range(n):
            if (r, c) in coordinates:
                continue

            if r == 0 or c == 0:
                # edges: top row, left column
                # step from the light to the left (top row) or above (left column);
                # of its unplaced neighbours, the next edge light has < 4
                # connections, while the one pointing inwards has 4
                prev = coordinates[(r, c-1)] if r == 0 else coordinates[(r-1, c)]
                candidates = [
                    nei for nei in adjList[prev]
                    if nei not in lights and len(adjList[nei]) < 4
                ]
            else:
                # inner cell: the only unplaced light connected to both
                # the light above and the light to the left
                candidates = list(
                    (adjList[coordinates[(r-1, c)]] & adjList[coordinates[(r, c-1)]])
                    - lights.keys()
                )

            light = candidates[0]
            coordinates[(r, c)] = light
            lights[light] = (r, c)

    # a square can face 8 ways: 4 rotations, each optionally mirrored
    orientations = [
        lambda r, c: (r, c),
        lambda r, c: (c, -r),
        lambda r, c: (-r, -c),
        lambda r, c: (-c, r),
        lambda r, c: (c, r),
        lambda r, c: (r, -c),
        lambda r, c: (-c, -r),
        lambda r, c: (-r, c),
    ]

    if not anchors:
        raise ValueError("need at least one anchor to position the grid")

    # any anchor works as the reference point for the shift
    ref_id, (ref_x, ref_y) = next(iter(anchors.items()))

    for orient in orientations:
        # shift that moves the reference anchor onto its target under this orientation
        x0, y0 = orient(*lights[ref_id])
        dx, dy = ref_x - x0, ref_y - y0

        def place(light_id: str) -> tuple:
            x, y = orient(*lights[light_id])
            return (x + dx, y + dy)

        # correct orientation if anchors 2 and 3 also land on their targets
        if all(place(a) == pos for a, pos in anchors.items()):
            return list(place(target))

    raise ValueError("no orientation matches the anchor coordinates")

if __name__ == "__main__":
    TESTS = [
        [
            ["7-8",
             "6-9,8",
             "1-4,6",
             "5-7,6,2",
             "9-2,4",
             "3-1",
             "8-3"],
            {"1": (11, 20), "2": (10, 22), "3": (12, 20)},
            "7",
        ],
    ]

    EXPECTED = [[12, 22]]
    test(part_2, TESTS, EXPECTED)
    print(part_2())