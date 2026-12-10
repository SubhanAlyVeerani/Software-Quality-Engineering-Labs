
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/automation-practice-form")
    driver.maximize_window()

    time.sleep(2)

    submit_btn = driver.find_element(By.ID, "submit")

    driver.execute_script("arguments[0].click();", submit_btn)

    time.sleep(1)

    required_fields = ["firstName", "lastName", "userNumber"]

    for field_id in required_fields:
        field = driver.find_element(By.ID, field_id)

        border_color = field.value_of_css_property("border-color")
        value = field.get_attribute("value")

        print("Field:", field_id)
        print("Value:", value)
        print("Border color:", border_color)
        print("--------------------")

    # Check gender selection
    gender_selected = driver.find_element(
        By.XPATH, "//input[@name='gender' and @value='Male']"
    ).is_selected()

    print("Male gender selected:", gender_selected)

finally:
    driver.quit()
