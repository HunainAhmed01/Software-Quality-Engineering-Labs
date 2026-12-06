# Name: Hunain Ahmed
# Roll No: CSC-23F-146 | Section: CS7C
# SQE Lab 01 - Exercise 4: Browser History

import time
from selenium import webdriver

driver = webdriver.Chrome()

# Three pages in sequence
driver.get("https://www.google.com")
time.sleep(2)
driver.get("https://www.wikipedia.org")
time.sleep(2)
driver.get("https://www.python.org")
time.sleep(2)

# back() twice
driver.back()
time.sleep(2)
driver.back()
time.sleep(2)
print("Title after Back operations:", driver.title)

# forward() once
driver.forward()
time.sleep(2)
print("Title after Forward        :", driver.title)

driver.quit()
