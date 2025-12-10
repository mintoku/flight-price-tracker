import time
from config import REGION, CHECK_INTERVAL_SECONDS, FLIGHT_NAME
from price_reader import run_get_price
from state import load_state, save_state
from notify import notify

def main():
    state = load_state()
    last_price = state.get("last_price")

    try:
        price = run_get_price()
    except Exception as e:
        notify(f"OCR error: {e}")
        return

    print(f"{datetime.now()} OCR found price: {price}")
    
    state["last_price"] = price
    save_state(state)

if __name__ == "__main__":
    while True:
        main()
        time.sleep(CHECK_INTERVAL_SECONDS)
