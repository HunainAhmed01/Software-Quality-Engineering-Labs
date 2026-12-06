"""Exercise 3 - Registration Form Basics (DemoQA practice form)"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://demoqa.com/automation-practice-form"

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 15)

try:
    # 1. Navigate
    driver.get(URL)

    # Remove ads/footer that can intercept clicks
    driver.execute_script(
        "var a=document.getElementById('fixedban'); if(a) a.remove();"
        "var f=document.querySelector('footer'); if(f) f.remove();"
    )

    # 2. Locate + 3. Interact
    first = wait.until(EC.presence_of_element_located((By.ID, "firstName")))
    last = driver.find_element(By.ID, "lastName")
    email = driver.find_element(By.ID, "userEmail")
    mobile = driver.find_element(By.ID, "userNumber")

    first.clear(); first.send_keys("Hunain")
    last.clear(); last.send_keys("Memon")
    email.clear(); email.send_keys("hunain.memon@example.com")

    # Gender radio is visually hidden -> click its label
    gender_label = driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']")
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", gender_label)
    gender_label.click()

    mobile.clear(); mobile.send_keys("03001234567")

    # 4. Verify
    gender_radio = driver.find_element(By.ID, "gender-radio-1")
    checks = {
        "First name": (first.get_attribute("value"), "Hunain"),
        "Last name": (last.get_attribute("value"), "Memon"),
        "Email": (email.get_attribute("value"), "hunain.memon@example.com"),
        "Mobile": (mobile.get_attribute("value"), "03001234567"),
        "Gender Male selected": (gender_radio.is_selected(), True),
    }
    for name, (actual, expected) in checks.items():
        status = "PASS" if actual == expected else "FAIL"
        print(f"{status} | {name}: actual={actual!r}, expected={expected!r}")

finally:
    input("Browser screenshot + console screenshot lo, phir Enter dabayein...")
    driver.quit()
