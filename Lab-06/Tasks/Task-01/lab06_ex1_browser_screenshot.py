"""Lab 06 - Exercise 1: Browser Screenshot (Wikipedia)"""
import os
import time
from selenium import webdriver

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "screenshots")
os.makedirs(OUT_DIR, exist_ok=True)

driver = webdriver.Chrome()
try:
    driver.get("https://www.wikipedia.org")
    driver.maximize_window()
    time.sleep(2)  # let the page render

    # Save the current browser viewport to a PNG file
    path = os.path.join(OUT_DIR, "wikipedia_screenshot.png")
    driver.save_screenshot(path)
    print("Screenshot saved:", path)
    print("File exists:", os.path.exists(path))

    # Alternative screenshot representations
    screenshot_b64 = driver.get_screenshot_as_base64()
    screenshot_bytes = driver.get_screenshot_as_png()
    print("Base64 characters:", len(screenshot_b64))
    print("PNG bytes:", len(screenshot_bytes))
finally:
    driver.quit()
