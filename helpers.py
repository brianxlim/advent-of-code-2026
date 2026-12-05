import os
import requests
import traceback
from dotenv import load_dotenv
from typing import List
from collections.abc import Callable

load_dotenv()
AOC_SESSION = os.getenv("AOC_SESSION")

def get_input_from_url(url: str) -> str:
    """
    Fetch input with given url, returning text of the response.
    """
    response = requests.get(url, cookies={"session": AOC_SESSION}).text.strip()

    return response

def test(func: Callable , cases: List, expected: List, name: str="") -> bool:
    """
    Run unit tests for given function. 

    Required: 
    - cases: test cases, arguments to the function
    - expected: expected answer for each corresponding test case
    
    Optional:
    - name: name of the test
    """
    name = name.strip()
    name = f"{name} " if len(name) > 0 else ""
    if len(cases) != len(expected):
        print(f"==== TEST {name}FAILED ====")
        print("Number of test cases given must match the number of expected results")
        return False

    failed = []

    for c, exp in zip(cases, expected):
        try:
            res = func(*c)
            if res != exp:
                failed.append((c, res, exp))
        except Exception as e:
            print(f"==== TEST {name}FAILED: input {c} ====")
            traceback.print_exc()
            return False

    if len(failed) > 0:
        print(f"==== TEST {name}FAILED ====")
        for c, res, exp in failed:
            print(f"    Case:     {c}")
            print(f"    Expected: {exp}")
            print(f"    Got:      {res}")
            print("========")

        return False

    print(f"==== TEST {name}PASSED ====")
    return True
