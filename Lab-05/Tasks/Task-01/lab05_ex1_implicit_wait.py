"""Lab 05 - Exercise 1: Implicit Wait (DemoQA dynamic properties)"""
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()

try:
    # Apply a 10-second implicit wait globally
    driver.implicitly_wait(10)
    driver.get("https://demoqa.com/dynamic-properties")

    # 1) Manual example: this button exists in the DOM from the start
    #    (it is only disabled), so the implicit wait returns immediately.
    start = time.time()
    btn = driver.find_element(By.ID, "enableAfter")
    print("Button text:", btn.text)
    print(f"'enableAfter' located in {time.time() - start:.2f} s")
    print("Button enabled right now?:", btn.is_enabled())

    # 2) This element is added to the DOM after ~5 s, so the implicit wait
    #    keeps polling until it appears (or 10 s pass).
    start = time.time()
    visible_btn = driver.find_element(By.ID, "visibleAfter")
    print("Button text:", visible_btn.text)
    print(f"'visibleAfter' located in {time.time() - start:.2f} s")

finally:
    input("Browser + console screenshot lo, phir Enter dabayein...")
    driver.quit()
