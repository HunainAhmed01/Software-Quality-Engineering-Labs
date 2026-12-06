"""Lab 07 - Task 21: Password confirmation - enter mismatched passwords and verify the error.
NOTE: the DemoQA practice form has NO password fields, so this task uses the
registration page of Practice Test Automation (practice.expandtesting.com/register),
which has Password and Confirm Password fields."""
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://practice.expandtesting.com/register"

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 15)

try:
    driver.get(URL)
    wait.until(EC.presence_of_element_located((By.ID, "username")))

    driver.find_element(By.ID, "username").send_keys("hunain_test_user")
    driver.find_element(By.ID, "password").send_keys("Password@123")
    driver.find_element(By.ID, "confirmPassword").send_keys("Different@456")   # mismatch
    print("Entered mismatched passwords: 'Password@123' vs 'Different@456'")

    submit_btn = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", submit_btn)
    submit_btn.click()

    # Read the error shown on the page
    msg_el = wait.until(EC.visibility_of_element_located(
        (By.CSS_SELECTOR, "#flash, .alert, .invalid-feedback")))
    time.sleep(0.5)
    msg = msg_el.text.strip()
    print("Error message on page:", repr(msg))
    print("Current URL:", driver.current_url)

    assert "match" in msg.lower(), "Expected a 'passwords do not match' style error"
    print("PASS - mismatched passwords were rejected with an error message.")
finally:
    input("Browser + console screenshot lo, phir Enter dabayein...")
    driver.quit()
