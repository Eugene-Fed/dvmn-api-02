import requests
import os
import json
from dotenv import load_dotenv

USER_PROFILE_URL = r"https://clc.li/api/account"


def get_pretty_json(data, indent=4, ensure_ascii=False):
    return json.dumps(data, indent=indent, ensure_ascii=ensure_ascii)


def main():
    load_dotenv()
    api_key = os.getenv("API_KEY")

    headers = {"Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"}

    response = requests.get(USER_PROFILE_URL, headers=headers)
    response.raise_for_status()

    print(get_pretty_json(response.json()))

if __name__ == "__main__":
    main()
