import requests
import os
from dotenv import load_dotenv

USER_PROFILE_URL = r'https://clc.li/api/account'


def main():
    load_dotenv()
    api_key = os.getenv("API_KEY")
    headers = {}


if __name__ == "__main__":
    main()
