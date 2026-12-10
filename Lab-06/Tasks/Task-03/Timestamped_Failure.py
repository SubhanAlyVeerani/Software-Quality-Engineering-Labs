
import unittest
from selenium import webdriver
from datetime import datetime

class TimestampScreenshotTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    def test_page_title(self):
        self.driver.get("https://www.google.com")

        # Change this expected title to an incorrect value
        # once to test screenshot capture.
        self.assertIn("Google", self.driver.title)

        print("Test completed.")

    def tearDown(self):
        result = self._outcome.result

        failed = (
            any(test is self for test, _ in result.failures)
            or any(test is self for test, _ in result.errors)
        )

        if failed:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"failure_{timestamp}.png"

            self.driver.save_screenshot(filename)
            print("Failure screenshot saved:", filename)

        self.driver.quit()


if __name__ == "__main__":
    unittest.main()
