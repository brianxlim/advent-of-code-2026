import requests
import os
from dotenv import load_dotenv

load_dotenv()
AOC_SESSION = os.getenv("AOC_SESSION")

def get_input_from_url(url: str) -> requests.Response:
    response = requests.get(url, cookies={"session": AOC_SESSION})

    return response
