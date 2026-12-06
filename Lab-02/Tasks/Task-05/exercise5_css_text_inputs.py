# Name: Hunain Ahmed
# Roll No: CSC-23F-146 | Section: CS7C
# SQE Lab 02 - Exercise 5: Find Text Inputs with CSS Selector

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.selenium.dev/selenium/web/web-form.html")

inputs = driver.find_elements(By.CSS_SELECTOR, 'input[type="text"]')
print("Number of text inputs found:", len(inputs))

for i, box in enumerate(inputs, start=1):
    print("Input", i, "- name:", box.get_attribute("name"))

driver.quit()
