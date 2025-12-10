import os
from dotenv import load_dotenv

load_dotenv()

DISCORD_WEBHOOK_URL="https://discord.com/api/webhooks/1445286464517832706/xJDFf2iq6E2HwkYRwHDVeAT247xIRFwtCAv-WZoZ4jNhftGvXs_tgNGbN4E7WRqcJ86q"

# Region where the price is located on your screen
# (x, y, width, height)
REGION = (912, 602, 97, 64)

CHECK_INTERVAL_SECONDS = 60 * 10  # e.g. check every 10 minutes
FLIGHT_NAME="Southwest 123 LAX → SJC on 2025-03-10"
FLIGHT_URL="https://www.southwest.com/air/booking/select-depart.html?originationAirportCode=SBA&destinationAirportCode=SMF&departureDate=2026-03-20&adultsCount=1&teensCount=0&olderChildCount=0&youngerChildCount=0&lapInfantPassengersCount=0&adultPassengersCount=1&passengerType=ADULT&int=HOMEQBOMAIR&departureTimeOfDay=ALL_DAY&reset=true&lang=en&fareType=USD&returnTimeOfDay=ALL_DAY&tripType=oneway&promoCode="