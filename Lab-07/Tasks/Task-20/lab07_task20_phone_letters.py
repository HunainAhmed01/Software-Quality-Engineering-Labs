"""Lab 07 - Task 20: Check that the phone number field does not accept letters."""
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


def fill_required(phone):
    driver.find_element(By.ID, "firstName").clear()
    driver.find_element(By.ID, "firstName").send_keys("Hunain")
    driver.find_element(By.ID, "lastName").clear()
    driver.find_element(By.ID, "lastName").send_keys("Memon")
    js_click(driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']"))
    phone_el = driver.find_element(By.ID, "userNumber")
    phone_el.clear()
    phone_el.send_keys(phone)
    return phone_el

try:
    # Test 1: letters in the phone field
    open_form()
    phone_el = fill_required("abcdefghij")
    typed = phone_el.get_attribute("value")
    print("Typed 'abcdefghij' -> field now contains:", repr(typed))
    pattern_bad = driver.execute_script("return arguments[0].validity.patternMismatch;", phone_el)
    print("patternMismatch:", pattern_bad, "| validationMessage:", repr(phone_el.get_attribute("validationMessage")))
    submit()
    print("Border colour after submit:", phone_el.value_of_css_property("border-color"))
    letters_submitted = modal_shown()
    print("Form submitted with letters?:", letters_submitted)
    print("RESULT letters:", "FAIL - letters accepted" if letters_submitted else "PASS - letters rejected")

    input("Letters test ka browser + console screenshot lo, phir Enter dabayein...")

    # Test 2 (control): valid 10-digit number
    open_form()
    phone_el = fill_required("0300123456")
    submit()
    valid_submitted = modal_shown()
    print("Control - valid number submitted?:", valid_submitted)
    print("RESULT control:", "PASS - valid number accepted" if valid_submitted else "CHECK - valid number rejected")
finally:
    input("Browser + console screenshot lo, phir Enter dabayein...")
    driver.quit()
