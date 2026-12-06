"""Lab 06 - Exercise 2: Element Screenshot
The manual uses the Google logo (ID 'hplogo'), which Google has changed/removed.
This version captures the Wikipedia logo instead, trying several locators."""
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "screenshots")
os.makedirs(OUT_DIR, exist_ok=True)

# Locators tried in order (first one found is used)
LOCATORS = [
    (By.CLASS_NAME, "central-textlogo"),
    (By.CSS_SELECTOR, ".central-textlogo-wrapper"),
    (By.TAG_NAME, "h1"),
]

driver = webdriver.Chrome()
driver.maximize_window()
try:
    driver.get("https://www.wikipedia.org")
    wait = WebDriverWait(driver, 15)

    logo = None
    for by, value in LOCATORS:
        try:
            logo = wait.until(EC.visibility_of_element_located((by, value)))
            print(f"Element found using {by} = {value!r}")
            break
        except Exception:
            continue
    if logo is None:
        raise RuntimeError("Logo element not found - inspect the page and update LOCATORS.")

    path = os.path.join(OUT_DIR, "wikipedia_logo.png")
    logo.screenshot(path)
    print("Element screenshot saved:", path)
    print("File exists:", os.path.exists(path))
finally:
    driver.quit()
