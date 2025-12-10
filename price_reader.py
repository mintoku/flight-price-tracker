from playwright.sync_api import sync_playwright
import pytesseract
from PIL import Image
import re
import time
import os
from datetime import datetime

FLIGHT_URL="https://www.southwest.com/air/booking/select-depart.html?originationAirportCode=SBA&destinationAirportCode=SMF&departureDate=2026-03-20&adultsCount=1&teensCount=0&olderChildCount=0&youngerChildCount=0&lapInfantPassengersCount=0&adultPassengersCount=1&passengerType=ADULT&int=HOMEQBOMAIR&departureTimeOfDay=ALL_DAY&reset=true&lang=en&fareType=USD&returnTimeOfDay=ALL_DAY&tripType=oneway&promoCode="
REGION = (912, 602, 97, 64)  # (x, y, width, height)

def get_price_from_image(img) -> float:
    text = pytesseract.image_to_string(img)
    print("OCR text:", text)

    match = re.search(r"\d+", text)
    if not match:
        raise ValueError("Could not find a number in OCR text.")
    return float(match.group(0))

def run_get_price():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)   # show browser
        page = browser.new_page()
        page.goto(FLIGHT_URL, wait_until="networkidle")
        time.sleep(3)  # wait for price to visually load

        # Take full-page screenshot
        image = page.screenshot(path="full.png")

        # save screenshot (debugging purposes)
        save_screenshot_folder = './'
        # Generate a unique filename with a timestamp
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = f'SCREENSHOT_{timestamp}.png'
        filepath = os.path.join(save_screenshot_folder, filename)
        image.save(filepath)


        # Crop to your region
        full_img = Image.open("full.png")
        x, y, w, h = REGION
        cropped = full_img.crop((x, y, x + w, y + h))
        cropped.save("price_crop.png")  # for debugging

        price = get_price_from_image(cropped)
        print("Detected price:", price)

        browser.close()
        return price
