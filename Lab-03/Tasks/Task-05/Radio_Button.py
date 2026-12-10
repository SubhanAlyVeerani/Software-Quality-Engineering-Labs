from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/radio-button")
    driver.maximize_window()
    time.sleep(2)

    # Locate Yes radio button
    yes_radio = driver.find_element(
        By.ID, "yesRadio"
    )

    yes_label = driver.find_element(
        By.CSS_SELECTOR, "label[for='yesRadio']"
    )

    # Select Yes
    yes_label.click()

    print("Yes selected:", yes_radio.is_selected())

    assert yes_radio.is_selected()

    # Locate Impressive radio button
    impressive_radio = driver.find_element(
        By.ID, "impressiveRadio"
    )

    impressive_label = driver.find_element(
        By.CSS_SELECTOR, "label[for='impressiveRadio']"
    )

    # Select Impressive
    impressive_label.click()

    print(
        "Impressive selected:",
        impressive_radio.is_selected()
    )

    print(
        "Yes still selected:",
        yes_radio.is_selected()
    )

    # Verify radio button behavior
    assert impressive_radio.is_selected()
    assert not yes_radio.is_selected()

    print("Exercise 5 completed successfully.")

    time.sleep(2)

finally:
    driver.quit()