# Lab 06 - Taking Screenshots

**Course:** Software Quality Engineering (SQE)  
**Student:** Hunain Ahmed (CSC-23F-146, CS7C)  
**Lab Instructor:** Hassan Raza  
**Tools:** Python, Selenium WebDriver, Google Chrome  

## Tasks

| Task | Title | Code | Screenshots / results |
|---|---|---|---|
| Task-01 | Browser Screenshot | `Tasks/Task-01/lab06_ex1_browser_screenshot.py` | `screenshots/task-01-console.png`, `results/wikipedia_screenshot.png` |
| Task-02 | Element Screenshot | `Tasks/Task-02/lab06_ex2_element_screenshot.py` | `screenshots/task-02-console.png`, `results/wikipedia_logo.png` |
| Task-03 | Screenshot on Test Failure | `Tasks/Task-03/lab06_ex3_failure_screenshot.py` | `screenshots/task-03-console.png`, `results/failure_screenshot.png` |
| Task-04 | Screenshots of Three Websites | `Tasks/Task-04/lab06_task1_three_websites.py` | `screenshots/task-04-console.png`, `results/site_wikipedia.png`, `results/site_python_org.png`, `results/site_demoqa.png` |
| Task-05 | Header-Only Screenshot | `Tasks/Task-05/lab06_task2_header_screenshot.py` | `screenshots/task-05-console.png`, `results/header_only.png` |

## Screenshot methods

```python
driver.save_screenshot("file.png")      # save viewport to file
driver.get_screenshot_as_base64()         # Base64 string
driver.get_screenshot_as_png()            # PNG bytes
element.screenshot("file.png")            # one element only
```

## Conclusion

The lab demonstrated capturing the browser viewport with save_screenshot(), retrieving screenshot data as Base64 and PNG bytes, capturing an individual element with element.screenshot(), and automatically saving a timestamped screenshot when a unittest test fails. Screenshots provide visual evidence for test results and make debugging of user-interface failures easier. Element locators must match the current website HTML, and the page should be fully loaded before capturing.
