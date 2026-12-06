"""Lab 06 - Task 1: Navigate to 3 different websites and save a screenshot of each."""
import os
import time
from selenium import webdriver

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "screenshots")
os.makedirs(OUT_DIR, exist_ok=True)

SITES = {
    "wikipedia": "https://www.wikipedia.org",
    "python_org": "https://www.python.org",
    "demoqa": "https://demoqa.com",
}

driver = webdriver.Chrome()
driver.maximize_window()
try:
    for name, url in SITES.items():
        driver.get(url)
        time.sleep(3)  # allow the page to render
        path = os.path.join(OUT_DIR, f"site_{name}.png")
        driver.save_screenshot(path)
        print(f"{url} -> saved {path}")
finally:
    driver.quit()
