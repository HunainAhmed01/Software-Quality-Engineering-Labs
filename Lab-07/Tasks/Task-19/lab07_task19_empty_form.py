"""Lab 07 - Task 19: Submit the registration form with ALL required fields empty
and verify the error indication for each required field."""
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

REQUIRED = {"First name": "firstName", "Last name": "lastName", "Mobile number": "userNumber"}

try:
    open_form()
    submit()

    all_ok = True
    for label, fid in REQUIRED.items():
        el = driver.find_element(By.ID, fid)
        color = el.value_of_css_property("border-color")
        missing = driver.execute_script("return arguments[0].validity.valueMissing;", el)
        msg = el.get_attribute("validationMessage")
        ok = missing and is_red(color)
        all_ok &= ok
        print(f"{label:14}: border={color} | valueMissing={missing} | message={msg!r} | {'PASS' if ok else 'FAIL'}")

    gender_missing = driver.execute_script(
        "return arguments[0].validity.valueMissing;", driver.find_element(By.ID, "gender-radio-1"))
    print("Gender        : valueMissing =", gender_missing)

    submitted = modal_shown()
    print("Form submitted (modal shown)?:", submitted)
    assert not submitted, "Form should NOT submit with empty required fields"
    print("PASS" if all_ok else "CHECK", "- empty form rejected, required fields highlighted.")
finally:
    input("Browser + console screenshot lo, phir Enter dabayein...")
    driver.quit()
