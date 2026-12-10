from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")
    driver.maximize_window()

    wait = WebDriverWait(driver, 15)

    # Button 1: Wait until enabled and clickable
    enabled_button = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )

    enabled_button.click()
    print("Enable After button clicked.")

    # Button 2: Wait until color-change button is visible
    color_button = wait.until(
        EC.visibility_of_element_located((By.ID, "colorChange"))
    )

    print("Color change button visible:", color_button.is_displayed())
    print("Button text:", color_button.text)
    print("Button class:", color_button.get_attribute("class"))

    # Button 3: Wait until button appears
    visible_button = wait.until(
        EC.visibility_of_element_located((By.ID, "visibleAfter"))
    )

    print("Visible After button visible:", visible_button.is_displayed())

finally:
    driver.quit()