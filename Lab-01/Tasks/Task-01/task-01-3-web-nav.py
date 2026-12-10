
from selenium import webdriver
import time

# Launch Chrome
driver = webdriver.Chrome()

# Open first website
driver.get("https://www.google.com")
print("Website 1 Title:", driver.title)
print("Website 1 URL:", driver.current_url)
time.sleep(2)

# Open second website
driver.get("https://www.wikipedia.org")
print("Website 2 Title:", driver.title)
print("Website 2 URL:", driver.current_url)
time.sleep(2)

# Open third website
driver.get("https://www.python.org")
print("Website 3 Title:", driver.title)
print("Website 3 URL:", driver.current_url)
time.sleep(2)

# Go back twice
driver.back()
time.sleep(2)
driver.back()
print("After Back Twice:", driver.title)

# Go forward once
driver.forward()
print("After Forward:", driver.title)

# Close browser
driver.quit()
