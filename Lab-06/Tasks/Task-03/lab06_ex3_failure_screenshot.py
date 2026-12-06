"""Lab 06 - Exercise 3 + Task 3: Screenshot on test failure (timestamped).
One test passes and one test deliberately FAILS so a failure screenshot is produced."""
import os
import unittest
from datetime import datetime
from functools import wraps
from selenium import webdriver

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "screenshots")
os.makedirs(OUT_DIR, exist_ok=True)


def screenshot_on_failure(test_method):
    """Decorator: on ANY failure/error, save a timestamped screenshot, then re-raise."""
    @wraps(test_method)
    def wrapper(self, *args, **kwargs):
        try:
            return test_method(self, *args, **kwargs)
        except Exception:
            stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            path = os.path.join(OUT_DIR, f"failure_{test_method.__name__}_{stamp}.png")
            self.driver.save_screenshot(path)
            print(f"\n[FAILURE] Screenshot saved: {path}")
            raise
    return wrapper


class ScreenshotTest(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    @screenshot_on_failure
    def test_page_title_passes(self):
        self.driver.get("https://www.wikipedia.org")
        self.assertIn("Wikipedia", self.driver.title)

    @screenshot_on_failure
    def test_page_title_fails(self):
        # Deliberate failure: Wikipedia's title does not contain "Facebook"
        self.driver.get("https://www.wikipedia.org")
        self.assertIn("Facebook", self.driver.title)

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main(verbosity=2)
