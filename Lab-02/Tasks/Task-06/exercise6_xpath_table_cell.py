# Name: Hunain Ahmed
# Roll No: CSC-23F-146 | Section: CS7C
# SQE Lab 02 - Exercise 6: Locate a Table Cell with XPath

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/html/html_tables.asp")

# 2nd <td> inside the 3rd <tr> of the customers table
cell = driver.find_element(By.XPATH, '(//table[@id="customers"]//tr)[3]/td[2]')
print("Cell text:", cell.text)

driver.quit()
