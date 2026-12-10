
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

try:
    # Create a simple registration form
    driver.get("data:text/html,<html><body><h2>Registration Form</h2><form id='register'><label>Password:</label><input type='password' id='password' required><br><br><label>Confirm Password:</label><input type='password' id='confirmPassword' required><br><br><button type='submit'>Register</button><p id='message'></p></form><script>document.getElementById('register').addEventListener('submit',function(e){e.preventDefault();let p=document.getElementById('password').value;let c=document.getElementById('confirmPassword').value;document.getElementById('message').textContent=p===c?'Registration successful':'Passwords do not match';});</script></body></html>")

    driver.maximize_window()

    password = driver.find_element(By.ID, "password")
    confirm_password = driver.find_element(By.ID, "confirmPassword")

    password.send_keys("Subhan123")
    confirm_password.send_keys("Subhan456")

    driver.find_element(By.TAG_NAME, "button").click()

    time.sleep(1)

    message = driver.find_element(By.ID, "message").text

    print("Password: Subhan123")
    print("Confirm Password: Subhan456")
    print("Validation Message:", message)

finally:
    driver.quit()
