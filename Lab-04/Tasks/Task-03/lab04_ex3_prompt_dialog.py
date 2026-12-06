"""Lab 04 - Exercise 3: Prompt Dialog (enter name + accept)"""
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

NAME = "Hunain Memon"

try:
    driver.get("https://demoqa.com/alerts")
    driver.execute_script(
        "var a=document.getElementById('fixedban'); if(a) a.remove();"
        "var f=document.querySelector('footer'); if(f) f.remove();"
    )

    click("promtButton")  # note: the site's ID really is spelled 'promtButton'
    wait.until(EC.alert_is_present())
    prompt = driver.switch_to.alert
    print("Prompt message:", prompt.text)

    prompt.send_keys(NAME)
    input("Prompt mein naam likha hai - screenshot lo, phir Enter dabayein...")
    prompt.accept()

    result = wait.until(EC.visibility_of_element_located((By.ID, "promptResult")))
    print("Prompt response:", result.text)
    assert NAME in result.text, "Name not found in response"
    print("PASS - entered name appears in the response text.")

finally:
    input("Browser + console screenshot lo, phir Enter dabayein...")
    driver.quit()
