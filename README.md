# Software Quality Engineering - Lab Work

| | |
|---|---|
| **Course Name** | Software Quality Engineering (SQE) |
| **Student Name** | Hunain Ahmed |
| **Registration / Roll No** | CSC-23F-146 |
| **Semester and Section** | 7th Semester, Section CS7C |
| **University** | Sindh Madressatul Islam University |
| **Lab Instructor** | Hassan Raza |

## About this repository

This single repository contains all Software Quality Engineering lab work for the semester. Every lab has its own folder. Inside each lab, every task has its own folder with the Python (Selenium WebDriver) source code, and the `Output` folder holds the execution screenshots and result files.

## Completed labs

| Lab | Topic | Tasks |
|---|---|---|
| [Lab-01](Lab-01) | Launch Browser & Navigate URLs (back, forward, refresh, title and URL) | Task-03 to Task-06 |
| [Lab-02](Lab-02) | Locating Web Elements (ID, name, CSS selector, XPath, tag name) | Task-03 to Task-06 |
| [Lab-03](Lab-03) | Interacting with Form Elements (text fields, checkbox, radio, dropdown) | Task-03 to Task-06 |
| [Lab-04](Lab-04) | Handling Alerts & Pop-ups (alert, confirm, prompt) | Task-01 to Task-03 |
| [Lab-05](Lab-05) | Waiting Mechanisms (implicit and explicit waits, timing comparison) | Task-01 to Task-03 |
| [Lab-06](Lab-06) | Taking Screenshots (browser, element, on test failure, multiple sites, header only) | Task-01 to Task-05 |
| [Lab-07](Lab-07) | Form Validation using Selenium (required fields, email, phone, password mismatch) | Task-01, 02, 19, 20, 21 |

Task folder numbers follow the exercise / task numbers in each lab manual.

## Repository structure

Each lab folder follows this layout:

- `Lab-XX/README.md` - short description of the lab
- `Lab-XX/Tasks/Task-XX/` - Python source code of each task
- `Lab-XX/Output/screenshots/` - execution screenshots
- `Lab-XX/Output/results/` - output files and results

## How to run

1. Install Python 3 and Google Chrome.
2. Install the dependency: `pip install selenium`
3. Run any task, for example: `python Lab-03/Tasks/Task-03/exercise3_registration_form.py`
