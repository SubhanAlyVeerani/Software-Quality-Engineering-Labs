from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# IMPLICIT WAIT
driver = webdriver.Chrome()

try:
    driver.implicitly_wait(10)
    driver.get("https://demoqa.com/dynamic-properties")

    start = time.time()

    button = driver.find_element(By.ID, "enableAfter")

    implicit_time = time.time() - start

    print("Implicit wait - Button text:", button.text)
    print("Implicit wait - Time:", round(implicit_time, 2), "seconds")

finally:
    driver.quit()


# EXPLICIT WAIT
driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")

    wait = WebDriverWait(driver, 15)

    start = time.time()

    button = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )

    explicit_time = time.time() - start

    print("Explicit wait - Button text:", button.text)
    print("Explicit wait - Time:", round(explicit_time, 2), "seconds")

finally:
    driver.quit()


# COMPARISON
print("\nWAIT COMPARISON")

print("Implicit wait:", round(implicit_time, 2), "seconds")
print("Explicit wait:", round(explicit_time, 2), "seconds")

print("Actual times depend on browser and network performance.")