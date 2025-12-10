import os
import time
import json
import re
from datetime import datetime
from discord import SyncWebhook
from playwright.sync_api import sync_playwright


import requests

SWA_API_URL = "https://www.southwest.com/api/air-booking/v1/air-booking/page/air/booking/shopping"

from dotenv import load_dotenv

load_dotenv()  # load from .env in the same folder

FLIGHT_NAME = os.getenv("FLIGHT_NAME", "My Flight")
FLIGHT_URL = os.getenv("FLIGHT_URL")
TARGET_PRICE = float(os.getenv("TARGET_PRICE", "0"))
CHECK_INTERVAL_MINUTES = int(os.getenv("CHECK_INTERVAL_MINUTES", "60"))
DISCORD_WEBHOOK = os.getenv("DISCORD_WEBHOOK_URL")
print(DISCORD_WEBHOOK)
webhook = SyncWebhook.from_url(DISCORD_WEBHOOK)

STATE_FILE = "flight_price_state.json"

# input: float price
# post: update json file of prices
def add_to_json(price):
    """Load last known price from disk."""
    try:
        with open(STATE_FILE, 'r+') as file:
            data = json.load(file)  # Load existing data
            if isinstance(data, list):
                data.append(price)  # Append new item to the list
                file.seek(0)  # Move cursor to the beginning of the file
                json.dump(data, file, indent=4)  # Write updated data
            else:
                print("Error: JSON file does not contain a top-level array.")
    except FileNotFoundError:
        # If the file doesn't exist, create it with the new item as a list
        with open(STATE_FILE, 'w') as file:
            json.dump([new_item], file, indent=4)
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON format in {STATE_FILE}")

def save_state(state):
    """Save state (last known price) to disk."""
    with open(STATE_FILE, "w") as f:
        json.dump(state, f)

def extract_price(html: str) -> float:
    return price

def get_price():
    

    return extract_price(content)

# send discord message

def send_message(message: str):
    webhook.send(message)

def check_flight():
    try:
        price = get_price()
    except Exception as e:
        print(f"Error: {e}")
        return
    add_to_json(price)

    print(f"Current price: **{format_price(price)}**\n")

    send_message(f"{datetime.now()} price for {FLIGHT_NAME}: {price}")

def main():
    print(f"Starting flight tracker for: {FLIGHT_NAME}")
    print(f"Checking every {CHECK_INTERVAL_MINUTES} minutes.")
    while True:
        check_flight()
        # convert minutes to seconds
        time.sleep(CHECK_INTERVAL_MINUTES * 60)

if __name__ == "__main__":
    main()