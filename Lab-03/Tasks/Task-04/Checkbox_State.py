from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

try:
    driver.get("https://the-internet.herokuapp.com/checkboxes")
    driver.maximize_window()
    time.sleep(2)

    # Locate first checkbox
    checkbox = driver.find_elements(
        By.CSS_SELECTOR, "input[type='checkbox']"
    )[0]

    # Check initial state
    initial_state = checkbox.is_selected()

    print("Initial state:", initial_state)

    # Click checkbox
    checkbox.click()

    after_first_click = checkbox.is_selected()

    print("After first click:", after_first_click)

    assert after_first_click != initial_state

    # Click again
    checkbox.click()

    after_second_click = checkbox.is_selected()

    print("After second click:", after_second_click)

    assert after_second_click == initial_state

    print("Exercise 4 completed successfully.")

    time.sleep(2)

finally:
    driver.quit()