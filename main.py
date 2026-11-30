import requests
import os
import json
from dotenv import load_dotenv

USER_PROFILE_API_URL = r"https://clc.li/api/account"
SHORT_LINK_API_URL = r"https://clc.li/api/url/add"
DEFAULT_URL_FOR_SHORT = r"https://google.com"


def get_pretty_json(data, indent=4, ensure_ascii=False, **kwargs):
    return json.dumps(data, indent=indent, ensure_ascii=ensure_ascii, **kwargs)


def shorten_url(url: str, headers: dict) -> str:
    payload = {"url": url}
    response = requests.post(SHORT_LINK_API_URL, headers=headers, json=payload)
    response.raise_for_status()

    return response.json()["shorturl"]


def main():
    load_dotenv()
    api_key = os.getenv("API_KEY")

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    url_for_short = \
        input("Set URL to get short one and press 'Enter': ").strip() \
        or DEFAULT_URL_FOR_SHORT

    short_url = shorten_url(url_for_short, headers=headers)

    print(short_url)


if __name__ == "__main__":
    main()
