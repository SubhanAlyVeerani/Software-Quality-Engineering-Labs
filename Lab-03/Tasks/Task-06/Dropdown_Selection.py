from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/select-menu")
    driver.maximize_window()
    time.sleep(2)

    # Locate dropdown
    dropdown_element = driver.find_element(
        By.ID, "oldSelectMenu"
    )

    dropdown = Select(dropdown_element)

    # Select by visible text
    dropdown.select_by_visible_text("Red")

    print(
        "Selected by visible text:",
        dropdown.first_selected_option.text
    )

    # Select by index
    dropdown.select_by_index(2)

    print(
        "Selected by index 2:",
        dropdown.first_selected_option.text
    )

    # Select by value
    dropdown.select_by_value("yellow")

    print(
        "Selected by value yellow:",
        dropdown.first_selected_option.text
    )

    print("Exercise 6 completed successfully.")

    time.sleep(2)

finally:
    driver.quit()