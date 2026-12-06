"""Lab 05 - Task 2: Compare implicit wait vs explicit wait timing.
Each test uses its OWN driver so the two wait types are never mixed."""
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://demoqa.com/dynamic-properties"
LOCATOR = (By.ID, "visibleAfter")   # appears after about 5 seconds


def implicit_test():
    driver = webdriver.Chrome()
    try:
        driver.implicitly_wait(10)           # global wait
        driver.get(URL)
        start = time.time()
        driver.find_element(*LOCATOR)
        return time.time() - start
    finally:
        driver.quit()


def explicit_test():
    driver = webdriver.Chrome()               # no implicit wait here
    try:
        driver.get(URL)
        start = time.time()
        WebDriverWait(driver, 15).until(EC.visibility_of_element_located(LOCATOR))
        return time.time() - start
    finally:
        driver.quit()


results = {}
results["Implicit wait (10 s)"] = implicit_test()
results["Explicit wait (15 s, visibility)"] = explicit_test()

print("\n=== Time taken to locate 'visibleAfter' ===")
for name, secs in results.items():
    print(f"{name:35s}: {secs:.2f} s")
print("\nBoth waits succeed once the element appears (~5 s).")
print("Implicit = global, checks presence only. Explicit = per-condition, more precise.")
input("\nConsole screenshot lo, phir Enter dabayein...")
