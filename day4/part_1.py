from helpers import get_input_from_url, test

INPUT_URL = "https://adventofcode.com/2026/day/4/input"
COLORS = "roygbv"

def min_instructions(barcode: str) -> int:
    indexes = {c: [] for c in COLORS}

    for i, c in enumerate(barcode):
        if c != "?":
            indexes[c].append(i)

    candidates = set([i + 1 for i in range(len(barcode))])

    # ban colors in the same slot
    v = indexes.values()

    return min(candidates)
    

def part_1():
    res = 0
    barcodes = get_input_from_url(INPUT_URL).strip().split("\n")

    for b in barcodes:
        res += min_instructions(b)

    return res


if __name__ == "__main__":
    TESTS = [
        ["rgbrgbrgbr"],
        ["?rv"],
        ["o??v???y"],
        ["??bg?v??"],
        ["??b?????"],
        ["???"],
    ]
    EXPECTED = [3, 2, 5, 4, 1, 1]
    test(min_instructions, TESTS, EXPECTED, "given")
    # print(part_1())
