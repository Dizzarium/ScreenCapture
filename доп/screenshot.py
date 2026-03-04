import pyautogui
import time

time.sleep(2)
iml = pyautogui.screenshot(region=(0, 0, 1928, 978))
time.sleep(1)
iml.save("savedimage.png")
