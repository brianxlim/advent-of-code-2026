from helpers import get_input_from_url
from day4.part_1 import INPUT_URL, min_instructions

def part_2():
    barcode = "".join(get_input_from_url(INPUT_URL).strip().split("\n"))
    print(barcode)
    return min_instructions(barcode)

if __name__ == "__main__":
    print(part_2())
