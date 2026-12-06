# Lab 07 - Form Validation using Selenium

**Course:** Software Quality Engineering (SQE)  
**Student:** Hunain Ahmed (CSC-23F-146, CS7C)  
**Lab Instructor:** Hassan Raza  
**Tools:** Python, Selenium WebDriver, Google Chrome  

## Tasks

| Task | Title | Code | Screenshots / results |
|---|---|---|---|
| Task-01 | Required Field Validation | `Tasks/Task-01/lab07_ex1_required_field.py` | `screenshots/task-01-browser.png`, `screenshots/task-01-console.png` |
| Task-02 | Email Format Validation | `Tasks/Task-02/lab07_ex2_email_validation.py` | `screenshots/task-02-browser.png`, `screenshots/task-02-console.png` |
| Task-19 | Empty Required Fields | `Tasks/Task-19/lab07_task19_empty_form.py` | `screenshots/task-19-browser.png`, `screenshots/task-19-console.png` |
| Task-20 | Phone Number Rejects Letters | `Tasks/Task-20/lab07_task20_phone_letters.py` | `screenshots/task-20-browser.png`, `screenshots/task-20-console.png` |
| Task-21 | Password Confirmation Mismatch | `Tasks/Task-21/lab07_task21_password_mismatch.py` | `screenshots/task-21-browser.png`, `screenshots/task-21-console.png` |

## Key techniques

```python
el.value_of_css_property("border-color")      # visible validation state
el.get_attribute("validationMessage")           # browser validation text
driver.execute_script("return arguments[0].validity.valueMissing;", el)
```

## Conclusion

The lab demonstrated how Selenium triggers form validation, inspects the visible validation state (border-color), and retrieves the browser’s validationMessage and validity properties. A form should not be judged only by whether it submits; the validation feedback and field state must also be checked. Browser-generated messages and CSS colours can vary with the browser and the site’s current styling, so the presence and meaning of the feedback matter more than exact wording.
