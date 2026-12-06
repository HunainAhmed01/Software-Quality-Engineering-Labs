"""Lab 07 - Exercise 2: Email Format Validation"""
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://demoqa.com/automation-practice-form"

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 15)


def open_form():
    driver.get(URL)
    wait.until(EC.presence_of_element_located((By.ID, "firstName")))
    # remove ads / footer that can cover the submit button
    driver.execute_script(
        "var a=document.getElementById(\"fixedban\"); if(a) a.remove();"
        "var f=document.querySelector(\"footer\"); if(f) f.remove();"
    )


def js_click(el):
    driver.execute_script("arguments[0].scrollIntoView({block:\"center\"});", el)
    try:
        el.click()
    except Exception:
        driver.execute_script("arguments[0].click();", el)


def submit():
    js_click(driver.find_element(By.ID, "submit"))
    time.sleep(1)


def is_red(css_color):
    """True if an rgb()/rgba() colour is clearly red."""
    nums = [int(float(x)) for x in css_color.replace("rgba(", "").replace("rgb(", "").replace(")", "").split(",")[:3]]
    return nums[0] > 150 and nums[1] < 100 and nums[2] < 100


def modal_shown():
    return any(e.is_displayed() for e in driver.find_elements(By.ID, "example-modal-sizes-title-lg"))

invalid_emails = ["notanemail", "missing@", "@nodomain.com", "user@.com"]
valid_email = "test@example.com"

try:
    open_form()
    email_field = driver.find_element(By.ID, "userEmail")

    for email in invalid_emails:
        email_field.clear()
        email_field.send_keys(email)
        submit()
        msg = email_field.get_attribute("validationMessage")
        valid = driver.execute_script("return arguments[0].validity.valid;", email_field)
        print(f"Email: {email!r:18} -> valid={valid}, Validation: {msg}")

    email_field.clear()
    email_field.send_keys(valid_email)
    valid = driver.execute_script("return arguments[0].validity.valid;", email_field)
    print("Valid-format email entered:", email_field.get_attribute("value"), "-> valid =", valid)
finally:
    input("Browser + console screenshot lo, phir Enter dabayein...")
    driver.quit()
