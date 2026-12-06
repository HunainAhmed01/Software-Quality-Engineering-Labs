"""Lab 04 - Exercise 2: Confirm Dialog (dismiss / Cancel)"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 15)

def click(element_id):
    """Scroll to the button and click it (JS click as fallback if ads block it)."""
    el = wait.until(EC.presence_of_element_located((By.ID, element_id)))
    driver.execute_script("arguments[0].scrollIntoView({block:\"center\"});", el)
    try:
        el.click()
    except Exception:
        driver.execute_script("arguments[0].click();", el)

try:
    driver.get("https://demoqa.com/alerts")
    driver.execute_script(
        "var a=document.getElementById('fixedban'); if(a) a.remove();"
        "var f=document.querySelector('footer'); if(f) f.remove();"
    )

    click("confirmButton")
    wait.until(EC.alert_is_present())
    confirm = driver.switch_to.alert
    print("Confirm text:", confirm.text)

    input("Confirm dialog open hai - screenshot lo, phir Enter dabayein...")
    confirm.dismiss()  # Click Cancel

    # Capture the result text shown on the page
    result = wait.until(EC.visibility_of_element_located((By.ID, "confirmResult")))
    print("Page result:", result.text)
    assert "Cancel" in result.text, "Unexpected confirm result"
    print("PASS - page shows the Cancel result.")

finally:
    input("Browser + console screenshot lo, phir Enter dabayein...")
    driver.quit()
