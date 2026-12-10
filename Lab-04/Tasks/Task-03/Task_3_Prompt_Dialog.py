from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/alerts")
    driver.maximize_window()

    # Trigger prompt dialog
    driver.find_element(By.ID, "promtButton").click()

    # Wait for alert
    WebDriverWait(driver, 10).until(EC.alert_is_present())

    # Switch to prompt
    prompt = driver.switch_to.alert

    # Print prompt message
    print("Prompt message:", prompt.text)

    # Enter name
    prompt.send_keys("Subhan Ali")

    # Accept prompt
    prompt.accept()

    # Verify webpage response
    result = driver.find_element(By.ID, "promptResult")

    print("Prompt response:", result.text)

finally:
    driver.quit()