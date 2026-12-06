# Lab 04 - Handling Alerts & Pop-ups

**Course:** Software Quality Engineering (SQE)  
**Student:** Hunain Ahmed (CSC-23F-146, CS7C)  
**Lab Instructor:** Hassan Raza  
**Tools:** Python, Selenium WebDriver, Google Chrome  
**Test page:** https://demoqa.com/alerts  

## Tasks

| Task | Title | Code | Screenshots / results |
|---|---|---|---|
| Task-01 | Simple Alert | `Tasks/Task-01/lab04_ex1_simple_alert.py` | `screenshots/task-01-alert-open.png`, `screenshots/task-01-console.png` |
| Task-02 | Confirm Dialog | `Tasks/Task-02/lab04_ex2_confirm_dialog.py` | `screenshots/task-02-confirm-open.png`, `screenshots/task-02-console.png` |
| Task-03 | Prompt Dialog | `Tasks/Task-03/lab04_ex3_prompt_dialog.py` | `screenshots/task-03-console.png` |

## Key Selenium pattern

```python
alert = driver.switch_to.alert
print(alert.text)
alert.accept()    # OK
# alert.dismiss() # Cancel
# alert.send_keys("text")  # prompt only
```

## Conclusion

The lab demonstrated switching from the web page to a JavaScript dialog with driver.switch_to.alert, reading the dialog text, accepting an alert, dismissing a confirm dialog, typing into a prompt with send_keys(), and verifying the resulting message on the web page. A JavaScript dialog is not an HTML element, so it is handled through the Alert interface and not with find_element(). Waiting with EC.alert_is_present() prevents NoAlertPresentException.
