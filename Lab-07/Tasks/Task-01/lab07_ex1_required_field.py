"""Lab 07 - Exercise 1: Required Field Validation (DemoQA practice form)"""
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

try:
    open_form()

    # Attempt to submit without filling required fields
    submit()

    # Inspect the first-name field's border colour
    first_name = driver.find_element(By.ID, "firstName")
    border_color = first_name.value_of_css_property("border-color")
    print("Border color (should be red):", border_color)
    print("Is red?:", is_red(border_color))
    print("Validation message:", first_name.get_attribute("validationMessage"))
finally:
    input("Browser + console screenshot lo, phir Enter dabayein...")
    driver.quit()
