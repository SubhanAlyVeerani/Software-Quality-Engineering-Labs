
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://www.python.org")
    driver.maximize_window()

    wait = WebDriverWait(driver, 10)

    header = wait.until(
        EC.visibility_of_element_located((By.TAG_NAME, "header"))
    )

    header.screenshot("website_header.png")

    print("Header screenshot saved.")

finally:
    driver.quit()
