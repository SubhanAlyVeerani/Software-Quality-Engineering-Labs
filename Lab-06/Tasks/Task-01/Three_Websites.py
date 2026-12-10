
from selenium import webdriver
import time

driver = webdriver.Chrome()

try:
    driver.maximize_window()

    websites = [
        ("https://www.wikipedia.org", "wikipedia.png"),
        ("https://www.google.com", "google.png"),
        ("https://www.python.org", "python.png")
    ]

    for url, filename in websites:
        driver.get(url)
        time.sleep(2)

        driver.save_screenshot(filename)

        print("Screenshot saved:", filename)

finally:
    driver.quit()
