import requests
import os
import json
from dotenv import load_dotenv

USER_PROFILE_API_URL = r"https://clc.li/api/account"
SHORT_LINK_API_URL = r"https://clc.li/api/url/add"
DEFAULT_URL_FOR_SHORT = r"https://google.com"


def get_pretty_json(data, indent=4, ensure_ascii=False, **kwargs):
    return json.dumps(data, indent=indent, ensure_ascii=ensure_ascii, **kwargs)


def shorten_url(str: url_for_short = ''):
    if not url_for_short:
        url_for_short = \
            input("Set URL to get short one and press 'Enter'").strip() \
            or DEFAULT_URL_FOR_SHORT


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
