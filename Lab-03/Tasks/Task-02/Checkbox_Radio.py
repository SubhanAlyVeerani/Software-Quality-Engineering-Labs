from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

try:
    # Open DemoQA practice form
    driver.get("https://demoqa.com/automation-practice-form")
    driver.maximize_window()
    time.sleep(2)

    # Locate checkbox
    checkbox = driver.find_element(
        By.ID, "hobbies-checkbox-1"
    )

    # Check initial state
    print("Initial checkbox state:", checkbox.is_selected())

    # Click checkbox label
    checkbox_label = driver.find_element(
        By.CSS_SELECTOR, "label[for='hobbies-checkbox-1']"
    )
    checkbox_label.click()

    # Verify checkbox state
    print("After clicking checkbox:", checkbox.is_selected())

    # Locate Male radio button
    radio = driver.find_element(
        By.ID, "gender-radio-1"
    )

    # Click radio button label
    radio_label = driver.find_element(
        By.CSS_SELECTOR, "label[for='gender-radio-1']"
    )
    radio_label.click()

    # Verify radio button
    print("Male radio selected:", radio.is_selected())

    print("Task 2 completed successfully.")

    time.sleep(2)

finally:
    driver.quit()