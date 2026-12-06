"""Lab 05 - Exercise 2 + Task 1: Explicit Wait with Expected Conditions
Interacts with each dynamically enabled element on DemoQA dynamic-properties."""
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://demoqa.com/dynamic-properties")
    driver.execute_script(
        "var a=document.getElementById('fixedban'); if(a) a.remove();"
        "var f=document.querySelector('footer'); if(f) f.remove();"
    )
    wait = WebDriverWait(driver, 15)

    # 1) Wait until the button is visible and enabled, then click it
    start = time.time()
    btn = wait.until(EC.element_to_be_clickable((By.ID, "enableAfter")))
    print(f"'enableAfter' became clickable after {time.time() - start:.2f} s")
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", btn)
    btn.click()
    print("Button clicked after it became clickable.")

    # 2) Wait until the color-change button actually changes colour
    start = time.time()
    color_btn = wait.until(EC.visibility_of_element_located((By.ID, "colorChange")))
    wait.until(lambda d: "text-danger" in color_btn.get_attribute("class"))
    print(f"'colorChange' turned red after {time.time() - start:.2f} s")
    print("Color change element visible:", color_btn.text)
    color_btn.click()
    print("Color change button clicked.")

    # 3) Wait until the 'Visible After 5 Seconds' button appears
    start = time.time()
    vis_btn = wait.until(EC.visibility_of_element_located((By.ID, "visibleAfter")))
    print(f"'visibleAfter' became visible after {time.time() - start:.2f} s")
    print("Visible-after element text:", vis_btn.text)
    vis_btn.click()
    print("Visible-after button clicked.")

    print("PASS - all dynamically enabled elements handled with explicit waits.")

finally:
    input("Browser + console screenshot lo, phir Enter dabayein...")
    driver.quit()
