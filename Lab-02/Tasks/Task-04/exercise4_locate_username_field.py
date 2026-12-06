# Name: Hunain Ahmed
# Roll No: CSC-23F-146 | Section: CS7C
# SQE Lab 02 - Exercise 4: Locate a Username Field

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/login")

# 1. By ID
user_id = driver.find_element(By.ID, "username")
print("Username field found using ID")

# 2. By Name
user_name = driver.find_element(By.NAME, "username")
print("Username field found using NAME")

# 3. By CSS Selector
user_css = driver.find_element(By.CSS_SELECTOR, "input#username")
print("Username field found using CSS SELECTOR")

# 4. By XPath
user_xpath = driver.find_element(By.XPATH, '//input[@name="username"]')
print("Username field found using XPATH")

driver.quit()
