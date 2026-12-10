from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/automation-practice-form")
    driver.maximize_window()
    time.sleep(2)

    # Locate form fields
    first_name = driver.find_element(By.ID, "firstName")
    last_name = driver.find_element(By.ID, "lastName")
    email = driver.find_element(By.ID, "userEmail")
    mobile = driver.find_element(By.ID, "userNumber")

    # Enter information
    first_name.send_keys("Ali")
    last_name.send_keys("Khan")
    email.send_keys("ali.khan@example.com")

    # Select Male gender
    male_radio = driver.find_element(
        By.ID, "gender-radio-1"
    )

    male_label = driver.find_element(
        By.CSS_SELECTOR, "label[for='gender-radio-1']"
    )

    male_label.click()

    mobile.send_keys("3001234567")

    # Verify entered values
    print("First name:", first_name.get_attribute("value"))
    print("Last name:", last_name.get_attribute("value"))
    print("Email:", email.get_attribute("value"))
    print("Male selected:", male_radio.is_selected())
    print("Mobile:", mobile.get_attribute("value"))

    # Verification
    assert first_name.get_attribute("value") == "Ali"
    assert last_name.get_attribute("value") == "Khan"
    assert email.get_attribute("value") == "ali.khan@example.com"
    assert male_radio.is_selected()
    assert mobile.get_attribute("value") == "3001234567"

    print("Exercise 3 completed successfully.")

    time.sleep(2)

finally:
    driver.quit()