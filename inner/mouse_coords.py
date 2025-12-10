# to quickly estimate where price is on screen (coordinates)

import pyautogui
import time

print('Press Ctrl-C to quit.')
try:
    while True:
        x, y = pyautogui.position()
        positionStr = 'X: ' + str(x).rjust(4) + ' Y: ' + str(y).rjust(4)
        print(positionStr, end='')
        print('\b' * len(positionStr), end='', flush=True) # Clears the line for continuous update
        time.sleep(0.1) # Add a small delay to prevent excessive CPU usage
except KeyboardInterrupt:
    print('\nDone.')