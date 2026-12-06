# Name: Hunain Ahmed
# Roll No: CSC-23F-146 | Section: CS7C
# SQE Lab 02 - Exercise 3: Count Links on Wikipedia

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.wikipedia.org")

links = driver.find_elements(By.TAG_NAME, "a")
print("Total number of links found:", len(links))

driver.quit()
