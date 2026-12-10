from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/alerts")
    driver.maximize_window()

    # Trigger confirmation dialog
    driver.find_element(By.ID, "confirmButton").click()

    # Wait for alert
    WebDriverWait(driver, 10).until(EC.alert_is_present())

    # Switch to confirmation dialog
    confirm = driver.switch_to.alert

    # Print confirmation message
    print("Confirm text:", confirm.text)

    # Dismiss dialog (Cancel)
    confirm.dismiss()

    # Get webpage response
    result = driver.find_element(By.ID, "confirmResult")

    print("Page result:", result.text)

finally:
    driver.quit()