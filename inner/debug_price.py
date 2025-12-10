import pyautogui

REGION = (912, 602, 97, 64)
img = pyautogui.screenshot(region=REGION)
img.save("debug_price.png")
 