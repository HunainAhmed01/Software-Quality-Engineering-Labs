"""Exercise 5 - Radio Button Selection (DemoQA practice form, Gender)"""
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

    wait.until(EC.presence_of_element_located((By.ID, "gender-radio-1")))

    # Locate all gender radio options
    radios = driver.find_elements(By.CSS_SELECTOR, "input[name='gender']")
    print("Gender options found:", len(radios))
    for r in radios:
        lbl = driver.find_element(By.CSS_SELECTOR, f"label[for='{r.get_attribute('id')}']")
        print(f" - {lbl.text} (id={r.get_attribute('id')})")

    def select_option(radio_id):
        label = driver.find_element(By.CSS_SELECTOR, f"label[for='{radio_id}']")
        driver.execute_script("arguments[0].scrollIntoView({block:'center'});", label)
        label.click()

    def states():
        return {r.get_attribute("id"): r.is_selected() for r in radios}

    # Select first option
    select_option("gender-radio-1")
    print("\nAfter selecting Male:", states())
    assert driver.find_element(By.ID, "gender-radio-1").is_selected()

    # Select a different option
    select_option("gender-radio-2")
    s = states()
    print("After selecting Female:", s)
    assert s["gender-radio-2"] is True
    assert s["gender-radio-1"] is False
    print("Selected count:", sum(s.values()))
    print("PASS - only one radio in the group is selected")

finally:
    input("Browser screenshot + console screenshot lo, phir Enter dabayein...")
    driver.quit()
