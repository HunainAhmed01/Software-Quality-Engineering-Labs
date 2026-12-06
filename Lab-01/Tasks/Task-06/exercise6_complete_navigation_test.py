# Name: Hunain Ahmed
# Roll No: CSC-23F-146 | Section: CS7C
# SQE Lab 01 - Exercise 6: Complete Navigation Test

import time
from selenium import webdriver

driver = webdriver.Chrome()
driver.maximize_window()

# First website
driver.get("https://www.google.com")
print("Site 1 Title:", driver.title)
print("Site 1 URL  :", driver.current_url)
time.sleep(2)

# Second website
driver.get("https://www.wikipedia.org")
print("Site 2 Title:", driver.title)
print("Site 2 URL  :", driver.current_url)
time.sleep(2)

# Back
driver.back()
print("After Back   :", driver.title)
time.sleep(2)

# Forward
driver.forward()
print("After Forward:", driver.title)
time.sleep(2)

# Refresh
driver.refresh()
print("After Refresh:", driver.title)
time.sleep(2)

driver.quit()
