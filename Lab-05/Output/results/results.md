# Lab 05 - Results

## Task 01 - Implicit Wait

Set a global 10-second implicit wait with driver.implicitly_wait(10), opened the DemoQA Dynamic Properties page and located the dynamic buttons. The time taken to locate each element was printed.

## Task 02 - Explicit Wait with Expected Conditions

Used WebDriverWait with expected conditions to interact with each dynamically enabled element: element_to_be_clickable for the Enable After button, a class-change condition for the Color Change button, and visibility_of_element_located for the Visible After button.

## Task 03 - Implicit vs Explicit Wait Timing

Timed how long implicit wait and explicit wait each take to locate the same dynamic element (Visible After 5 Seconds button). Each test used its own driver so the two wait types were not mixed.

## Wait comparison

| Wait type | Measured time (s) | Observation |
|---|---|---|
| Implicit wait (10 s) | 4.98 | Polled the DOM until the element appeared. |
| Explicit wait (15 s) | 5.30 | Waited until the element was visible. |

### Brief comparison

Both waits located the delayed element once it appeared after about 5 seconds, and neither failed with NoSuchElementException because they paused instead of failing immediately. The implicit wait is a global setting: it only polls the DOM for the element to be present each time find_element() is called. Because the Enable After button already exists in the DOM (it is only disabled), the implicit wait located it at once, even though it could not yet be clicked.

The explicit wait targets one element and one condition, for example element_to_be_clickable or visibility_of_element_located. It therefore waits until the element is truly ready for the action, which is more precise and reliable. Explicit waits are the preferred approach for dynamic pages. Implicit and explicit waits should not be mixed in the same test because their timeouts can combine and make the total delay hard to predict.
