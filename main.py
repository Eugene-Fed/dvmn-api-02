import requests
import os
import json
from dotenv import load_dotenv
from urllib.parse import urlparse

USER_PROFILE_API_URL = r"https://clc.li/api/account"
DEFAULT_URL_FOR_SHORT = r"https://google.com"


def get_pretty_json(data, indent=4, ensure_ascii=False, **kwargs):
    # TODO удалить если не пригодится
    return json.dumps(data, indent=indent, ensure_ascii=ensure_ascii, **kwargs)


def strip_url(url: str) -> str:
    parsed = urlparse(url)
    return f"{parsed.netloc}{parsed.path}"


def shorten_url(url: str, token: str) -> str:
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    payload = {"url": url}
    response = requests.post(
        r"https://clc.li/api/url/add",
        headers=headers,
        json=payload
    )
    response.raise_for_status()
    response_data = response.json()

    if response_data["error"]:
        raise requests.exceptions.HTTPError(response_data.get("message"))

    return response.json()["shorturl"]


def load_urls_stats(token: str, limit=0) -> json:
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    if limit:
        payload={"limit": limit}
    else:
        payload={}

    response = requests.get(
        r"https://clc.li/api/urls",
        headers=headers,
        params=payload
    )
    response.raise_for_status()
    url_full_stats = response.json()["data"]["urls"]

    # print(get_pretty_json(urls_stats))
    url_short_stats = list()
    for stat in url_full_stats:
        url_short_data = {
            "id": stat["id"],
            "alias": stat["alias"],
            "longurl": stat["longurl"],
            "shorturl": stat["shorturl"],
            "clicks": stat["clicks"]
        }
        url_short_stats.append(url_short_data)

    return url_short_stats


def count_clicks(url_path: str, token: str) -> int:
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    payload = {"short": url_path}
    response = requests.get(
        r"https://clc.li/api/urls",
        headers=headers,
        params=payload
    )
    response.raise_for_status()
    response_data = response.json()

    print(get_pretty_json(response_data))
    if response_data["error"]:
        raise requests.exceptions.HTTPError(response_data.get("message"))

    return response.json()["data"]["clicks"]


def main():
    load_dotenv()
    api_key = os.getenv("API_KEY")

    # url_for_short = \
    #     input("Set URL to get short one and press 'Enter': ").strip() \
    #     or DEFAULT_URL_FOR_SHORT

    # try:
    #     short_url = shorten_url(url_for_short, token=api_key)
    #     print(f"Короткая ссылка: {strip_url(short_url)}")
    # except requests.exceptions.HTTPError as e:
    #     print(e)
    try:
        stats = load_urls_stats(token=api_key)
        print(f"Ссылки: \n{get_pretty_json(stats)}")

        clicks_count = count_clicks(url_path="https://clc.li/GgfdsiKb", token=api_key)
        print(f"Short link 'https://clc.li/GgfdsiKb' has {clicks_count} clicks")

    except requests.exceptions.HTTPError as e:
        print(e)


if __name__ == "__main__":
    main()
