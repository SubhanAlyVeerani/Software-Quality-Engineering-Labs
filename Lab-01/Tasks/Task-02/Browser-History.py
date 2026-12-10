
from selenium import webdriver
import time

# Launch Chrome
driver = webdriver.Chrome()

# Open first page
driver.get("https://www.google.com")
time.sleep(2)

# Open second page
driver.get("https://www.wikipedia.org")
time.sleep(2)

# Open third page
driver.get("https://www.python.org")
time.sleep(2)

# Go back twice
driver.back()
time.sleep(2)

driver.back()
time.sleep(2)

print("Title After Going Back Twice:", driver.title)

# Go forward once
driver.forward()
time.sleep(2)

print("Title After Going Forward:", driver.title)

# Close browser
driver.quit()
