from collections import Counter
from helpers import get_input_from_url, test

INPUT_URL="https://adventofcode.com/2026/day/2/input"
POSITIONS = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}
WAYPOINT_LENGTH = len(POSITIONS)

def get_distance(program: 'str | None'=None, rearrange: bool=False) -> int:
    if program is None:
        program = get_input_from_url(INPUT_URL)

    res = 0
    prev = "r"

    if not rearrange:
        for c in program:
            if POSITIONS[c] > POSITIONS[prev]:
                res += POSITIONS[c] - POSITIONS[prev]
            else:
                res += WAYPOINT_LENGTH - (POSITIONS[prev] - POSITIONS[c])

            prev = c

        return res

    count = Counter(program)
    OPTIMIZED_PATH = "rvbgyo"

    for c in OPTIMIZED_PATH:
        if c not in count:
            continue

        if POSITIONS[c] > POSITIONS[prev]:
            res += (POSITIONS[c] - POSITIONS[prev]) + (WAYPOINT_LENGTH * (count[c] - 1))
        else:
            res += (WAYPOINT_LENGTH - (POSITIONS[prev] - POSITIONS[c])) + (WAYPOINT_LENGTH * (count[c] - 1))

        prev = c

    return res

if __name__ == "__main__":
    # ============
    # == PART 1 ==
    # ============
    # print(get_distance())

    # ============
    # == PART 2 ==
    # ============
    TESTS = [
        ["rybryb", True], ["vrvbvg", True], ["groovyyoyo", True], ["roygbvroygbvroygbv", True]
    ]
    EXPECTED = [32, 33, 55, 103]
    test(get_distance, TESTS, EXPECTED)
    print(get_distance(rearrange=True))
