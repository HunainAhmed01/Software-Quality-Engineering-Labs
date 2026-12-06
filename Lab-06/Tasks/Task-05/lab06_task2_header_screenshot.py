"""Lab 06 - Task 2: Capture a screenshot only of the header section of a website."""
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "screenshots")
os.makedirs(OUT_DIR, exist_ok=True)

URL = "https://en.wikipedia.org/wiki/Selenium_(software)"
LOCATORS = [
    (By.CSS_SELECTOR, "header.vector-header"),
    (By.TAG_NAME, "header"),
    (By.CSS_SELECTOR, "#mw-head"),
    (By.TAG_NAME, "nav"),
]

driver = webdriver.Chrome()
driver.maximize_window()
try:
    driver.get(URL)
    wait = WebDriverWait(driver, 15)

    header = None
    for by, value in LOCATORS:
        try:
            header = wait.until(EC.visibility_of_element_located((by, value)))
            print(f"Header found using {by} = {value!r}")
            break
        except Exception:
            continue
    if header is None:
        raise RuntimeError("Header not found - inspect the page and update LOCATORS.")

    path = os.path.join(OUT_DIR, "header_only.png")
    header.screenshot(path)
    print("Header screenshot saved:", path)
    print("File exists:", os.path.exists(path))
finally:
    driver.quit()
