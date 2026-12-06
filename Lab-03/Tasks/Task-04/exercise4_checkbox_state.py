"""Exercise 4 - Checkbox State Verification (DemoQA practice form, Hobbies)"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://demoqa.com/automation-practice-form"

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 15)

try:
    driver.get(URL)
    driver.execute_script(
        "var a=document.getElementById('fixedban'); if(a) a.remove();"
        "var f=document.querySelector('footer'); if(f) f.remove();"
    )

    checkbox = wait.until(EC.presence_of_element_located((By.ID, "hobbies-checkbox-1")))
    # Input is hidden, so the visible <label> is what we click
    label = driver.find_element(By.CSS_SELECTOR, "label[for='hobbies-checkbox-1']")
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", label)

    # Initial state (never assume it)
    initial = checkbox.is_selected()
    print("Initial state:", initial)

    # Click once -> state should flip
    label.click()
    after_first = checkbox.is_selected()
    print("After 1st click:", after_first)
    print("PASS" if after_first == (not initial) else "FAIL", "- state toggled")

    # Click again -> should return to original
    label.click()
    after_second = checkbox.is_selected()
    print("After 2nd click:", after_second)
    print("PASS" if after_second == initial else "FAIL", "- returned to original state")

finally:
    input("Browser screenshot + console screenshot lo, phir Enter dabayein...")
    driver.quit()
