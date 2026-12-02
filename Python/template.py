import os
import dotenv
import requests

# Stolen from NickJ
# Load cookie value from .env file
dotenv.load_dotenv()

# Define function for downloading input data
def get_input_data(year, day):
    """Dynamically pulls the input value for the signed in user"""
    url = f"https://adventofcode.com/{year}/day/{day}/input"
    cookie_value = os.getenv('COOKIE')
    response = requests.get(
        url=url,
        timeout=10,
        headers={
            "Cookie" : cookie_value
        }
    ).text
    return response

input = get_input_data(2026,1)