# Name: Hunain Ahmed
# Roll No: CSC-23F-146 | Section: CS7C
# SQE Lab 01 - Exercise 5: Refresh Verification

import time
from selenium import webdriver

driver = webdriver.Chrome()

driver.get("https://www.python.org")
time.sleep(2)

title_before = driver.title
print("Title before refresh:", title_before)

driver.refresh()
time.sleep(2)

title_after = driver.title
print("Title after refresh :", title_after)

if title_before == title_after:
    print("Result: Title remained the SAME before and after refresh.")
else:
    print("Result: Title CHANGED after refresh.")

driver.quit()
