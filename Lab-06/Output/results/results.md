# Lab 06 - Results

## Task 01 - Browser Screenshot

Opened Wikipedia, maximized the window, waited for the page to render and saved the browser viewport with save_screenshot(). The Base64 and PNG-bytes representations were also printed.

## Task 02 - Element Screenshot

Located a single element (the Wikipedia logo) and saved only that element with element.screenshot(). The manual’s Google logo ID (hplogo) no longer exists on Google, so the Wikipedia logo was used with fallback locators.

## Task 03 - Screenshot on Test Failure

A unittest test case saves a timestamped screenshot whenever a test fails. One test passes and one test deliberately fails so that a failure screenshot is generated.

## Task 04 - Screenshots of Three Websites

Navigated to three different websites (Wikipedia, Python.org, DemoQA) and saved one screenshot for each.

## Task 05 - Header-Only Screenshot

Captured a screenshot of only the header section of a website using element.screenshot() on the header element.
