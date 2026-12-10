
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/automation-practice-form")
    driver.maximize_window()

    time.sleep(2)

    phone = driver.find_element(By.ID, "userNumber")

    phone.send_keys("ABCXYZ")

    entered_value = phone.get_attribute("value")

    print("Entered alphabetical characters: ABCXYZ")
    print("Actual phone field value:", entered_value)

    if entered_value == "":
        print("PASS: Alphabetical characters were rejected.")
    else:
        print("FAIL: Alphabetical characters were accepted.")

finally:
    driver.quit()
