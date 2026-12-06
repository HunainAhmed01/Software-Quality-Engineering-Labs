# Lab 05 - Waiting Mechanisms (Basic)

**Course:** Software Quality Engineering (SQE)  
**Student:** Hunain Ahmed (CSC-23F-146, CS7C)  
**Lab Instructor:** Hassan Raza  
**Tools:** Python, Selenium WebDriver, Google Chrome  
**Test page:** https://demoqa.com/dynamic-properties  

## Tasks

| Task | Title | Code | Screenshots / results |
|---|---|---|---|
| Task-01 | Implicit Wait | `Tasks/Task-01/lab05_ex1_implicit_wait.py` | `screenshots/task-01-browser.png`, `screenshots/task-01-console.png` |
| Task-02 | Explicit Wait with Expected Conditions | `Tasks/Task-02/lab05_ex2_explicit_wait.py` | `screenshots/task-02-browser.png`, `screenshots/task-02-console.png` |
| Task-03 | Implicit vs Explicit Wait Timing | `Tasks/Task-03/lab05_task2_compare_waits.py` | `screenshots/task-03-console.png` |

## Key Selenium patterns

```python
# Implicit wait (global)
driver.implicitly_wait(10)

# Explicit wait (per condition)
wait = WebDriverWait(driver, 15)
btn = wait.until(EC.element_to_be_clickable((By.ID, "enableAfter")))
```

## Conclusion

The lab demonstrated implicit waits with implicitly_wait(), explicit waits with WebDriverWait and Expected Conditions, and a timing comparison of both on the DemoQA Dynamic Properties page. Explicit waits give finer control and fewer timing errors on dynamic elements.
