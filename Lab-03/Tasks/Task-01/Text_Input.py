from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()

try:
    # Open Google
    driver.get("https://www.google.com")
    driver.maximize_window()
    time.sleep(2)

    # Locate Google search field
    search = driver.find_element(By.NAME, "q")

    # Type first query
    search.send_keys("Selenium WebDriver tutorial")
    time.sleep(2)

    # Clear existing text
    search.clear()

    # Type second query
    search.send_keys("Software Quality Engineering")
    time.sleep(2)

    # Press Enter
    search.send_keys(Keys.RETURN)
    time.sleep(3)

    # Display page title
    print("Results page title:", driver.title)

    print("Task 1 completed successfully.")

finally:
    driver.quit()