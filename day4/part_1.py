from helpers import get_input_from_url, test

INPUT_URL = "https://adventofcode.com/2026/day/4/input"
COLORS = "roygbv"

def min_instructions(barcode: str) -> int:
    # try each cycle length k; position i uses instruction i % k
    for k in range(1, len(barcode) + 1):
        slots = {}  # slot -> color it must be
        ok = True

        for i, c in enumerate(barcode):
            if c == "?":
                continue

            slot = i % k
            if slot in slots and slots[slot] != c:
                ok = False  # two different colors in one slot
                break

            slots[slot] = c

        if ok:
            return k
    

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
    print(part_1())
