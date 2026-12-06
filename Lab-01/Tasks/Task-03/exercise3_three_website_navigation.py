# Name: Hunain Ahmed
# Roll No: CSC-23F-146 | Section: CS7C
# SQE Lab 01 - Exercise 3: Three Website Navigation

import time
from selenium import webdriver

driver = webdriver.Chrome()

sites = [
    "https://www.google.com",
    "https://www.wikipedia.org",
    "https://www.python.org",
]

for url in sites:
    driver.get(url)
    print("Title      :", driver.title)
    print("Current URL:", driver.current_url)
    print("-" * 40)
    time.sleep(2)

# back() twice
driver.back()
time.sleep(2)
driver.back()
time.sleep(2)
print("After 2x Back    :", driver.title)

# forward() once
driver.forward()
time.sleep(2)
print("After 1x Forward :", driver.title)

driver.quit()
