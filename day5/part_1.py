from helpers import get_input_from_url, test
import re

INPUT_URL = "https://adventofcode.com/2026/day/5/input"

# At most 3 button presses
MAXIMUM_PRESSES = 3

APPEND_RE = re.compile(r"\[([0-9]+)\]")
MULTIPLY_RE = re.compile(r"\[\*([0-9]+)\]")
DIVIDE_RE = re.compile(r"\[/([0-9]+)\]")
REPLACE_RE = re.compile(r"\[([0-9]+)->([0-9]+)\]")

def _apply_effect(button: str, value: int) -> int:
    """
    Apply button effect to value and return the new displayed value.
    """
    if m := APPEND_RE.fullmatch(button):
        return int(str(value) + m[1])
    if m := MULTIPLY_RE.fullmatch(button):
        return value * int(m[1])
    if m := DIVIDE_RE.fullmatch(button):
        return value // int(m[1])
    if m := REPLACE_RE.fullmatch(button):
        return int(str(value).replace(m[1], m[2]))
    if button == "[oct]":
        return int(oct(value)[2:])
    if button == "[bksp]":
        return value // 10
    raise ValueError(f"unknown button {button}")

def count_ways(buttons: 'str | None' = None) -> int:
    """
    Sum of every distinct value reachable from 0 in at most MAXIMUM_PRESSES presses.
    """
    if buttons is None:
        buttons = get_input_from_url(INPUT_URL)

    buttons = buttons.split()

    # every number reachable so far (0 = no buttons pressed)
    all_reachable = {0}
    
    # numbers reachable with exactly `presses` presses
    latest = {0}

    for _presses in range(1, MAXIMUM_PRESSES + 1):
        # press every button on every number from the previous round
        next_latest = set()
        for value in latest:
            for button in buttons:
                next_latest.add(_apply_effect(button, value))

        latest = next_latest
        all_reachable |= latest

    return sum(all_reachable)


if __name__ == "__main__":
    TESTS = [
        ["[9] [*9] [/2] [1->9] [oct] [bksp]"],
    ]

    EXPECTED = [
        4268,
    ]

    test(count_ways, TESTS, EXPECTED)
    print(count_ways())
