"""Exercise 6 - Dropdown Selection (DemoQA standard HTML <select>)"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://demoqa.com/select-menu"

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 15)

try:
    driver.get(URL)
    driver.execute_script(
        "var a=document.getElementById('fixedban'); if(a) a.remove();"
        "var f=document.querySelector('footer'); if(f) f.remove();"
    )

    # 'Old Style Select Menu' is a standard HTML <select>
    dropdown_el = wait.until(EC.presence_of_element_located((By.ID, "oldSelectMenu")))
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", dropdown_el)
    select = Select(dropdown_el)

    # List real options so we only choose ones that exist
    print("Available options:")
    for i, o in enumerate(select.options):
        print(f"  index={i}  value={o.get_attribute('value')!r}  text={o.text!r}")

    # 1. By visible text
    select.select_by_visible_text("Green")
    print("\nBy visible text  ->", select.first_selected_option.text)

    # 2. By index
    select.select_by_index(4)
    print("By index (4)     ->", select.first_selected_option.text)

    # 3. By value (taken from the live HTML of option index 6)
    value = select.options[6].get_attribute("value")
    select.select_by_value(value)
    print(f"By value ({value!r}) ->", select.first_selected_option.text)

finally:
    input("Browser screenshot + console screenshot lo, phir Enter dabayein...")
    driver.quit()
