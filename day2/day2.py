from helpers import get_input_from_url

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

def get_distance(program: 'str | None'=None) -> int:
    if program is None:
        program = get_input_from_url(INPUT_URL)

    res = 0
    prev = "r"

    for c in program:
        if POSITIONS[c] > POSITIONS[prev]:
            res += POSITIONS[c] - POSITIONS[prev]
        else:
            res += WAYPOINT_LENGTH - (POSITIONS[prev] - POSITIONS[c])

        prev = c

    return res

p1 = "roygbv"
p2 = "vbgyor"
p3 = "vvvvvv"

if __name__ == "__main__":
    # print(get_distance(p1))
    # print(get_distance(p2))
    # print(get_distance(p3))
    print(get_distance())
