from helpers import get_input_from_url, test
from day5.part_1 import apply_effect

INPUT_URL = "https://adventofcode.com/2026/day/5/input"
MAX_VALUE = 9999

def count_ways(buttons: 'str | None' = None) -> int:
    """
    Sum of every distinct value reachable from 0 without exceeding MAX_VALUE.
    """
    if buttons is None:
        buttons = get_input_from_url(INPUT_URL)

    buttons = buttons.split()

    # every number reachable so far (0 = no buttons pressed)
    all_reachable = {0}
    
    # numbers found for the first time last round
    latest = {0}

    # stop once a round finds nothing new: at most MAX_VALUE + 1 numbers exist
    while latest:
        # press every button on every new number from the previous round
        next_latest = set()
        for value in latest:
            for button in buttons:
                next_value = apply_effect(button, value)

                if next_value <= MAX_VALUE:
                    next_latest.add(next_value)

        # keep only numbers never seen before; old ones were already expanded
        latest = next_latest - all_reachable
        all_reachable |= latest

    return sum(all_reachable)


if __name__ == "__main__":
    TESTS = [
        ["[9] [*9] [/2] [1->9] [oct] [bksp]"],
    ]

    EXPECTED = [
        35332647,
    ]

    test(count_ways, TESTS, EXPECTED)
    print(count_ways())
