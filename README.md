# Software Quality Engineering – Selenium Lab Work

## 📌 Introduction

This repository contains practical lab work for the **Software Quality Engineering (SQE)** course at Sindh Madressatul Islam University (SMIU).

The lab exercises are implemented using **Python and Selenium WebDriver** to understand web application testing, browser automation, form interactions, validation, waits, JavaScript alerts, and screenshot capturing.

## 🛠️ Technologies Used

- Python
- Selenium WebDriver
- Google Chrome
- Visual Studio Code
- HTML and CSS (for form testing)
- Python unittest

## ⚙️ Installation and Setup

### 1. Install Python

Download and install Python from:

https://www.python.org/downloads/

### 2. Install Selenium

Open the VS Code terminal and run:

```bash
pip install selenium
```

### 3. Browser Setup

Install Google Chrome. Selenium uses Chrome WebDriver to automate browser activities.

### 4. Run Python Programs

Use the following command:

```bash
python filename.py
```

Replace `filename.py` with the name of the Python program you want to execute.

---

## 📚 Lab Work and Practical Exercises

### Lab 01 – Selenium Environment and Basic Browser Automation

Introduction to Selenium WebDriver and browser automation.

**Topics:**
- Opening a browser using Selenium.
- Navigating to websites.
- Maximizing browser windows.
- Locating web elements.
- Closing the browser.

### Lab 02 – Manual Web Application Testing

Manual testing of a web application using the SauceDemo website.

**Topics:**
- Understanding the application interface.
- Performing manual test cases.
- Observing application behavior.
- Capturing screenshots as testing evidence.

### Lab 03 – Interacting with Form Elements

Practicing Selenium methods for interacting with web forms.

**Topics:**
- `send_keys()`
- `clear()`
- `click()`
- `is_selected()`
- Selenium Select class.
- Working with text fields, checkboxes, radio buttons, and dropdowns.

**Python Files:**
- `Task_1_Text_Input.py`
- `Task_2_Checkbox_Radio.py`
- `Exercise_3_Registration_Form.py`
- `Exercise_4_Checkbox_State.py`
- `Exercise_5_Radio_Button.py`
- `Exercise_6_Dropdown_Selection.py`

### Lab 04 – JavaScript Alerts

Testing JavaScript alerts using Selenium WebDriver.

**Topics:**
- Simple alerts.
- Confirmation alerts.
- Prompt alerts.
- Accepting and dismissing alerts.
- Entering text into prompt alerts.
- Switching between browser windows and alerts.

**Python File:**
- `Lab_JavaScript_Alerts.py`

### Lab 05 – Selenium Waits

Understanding implicit and explicit waits for dynamic web elements.

**Topics:**
- Implicit Wait.
- Explicit Wait.
- WebDriverWait.
- Expected Conditions.
- Waiting for clickable elements.
- Waiting for visible elements.
- Comparing element wait times.

**Python Files:**
- `Exercise_1_Implicit_Wait.py`
- `Exercise_2_Explicit_Wait.py`
- `Task_1_Dynamic_Buttons.py`
- `Task_2_Compare_Waits.py`

### Lab 06 – Selenium Screenshots

Capturing screenshots of browser pages and individual web elements.

**Topics:**
- Browser screenshots.
- Element screenshots.
- Base64 screenshot representation.
- PNG screenshot bytes.
- Screenshots on test failure.
- Timestamped screenshots.

**Python Files:**
- `Exercise_1_Browser_Screenshot.py`
- `Exercise_2_Element_Screenshot.py`
- `Exercise_3_Test_Failure.py`
- `Task_1_Three_Websites.py`
- `Task_2_Header_Screenshot.py`
- `Task_3_Timestamped_Failure.py`

**Screenshot Examples:**
- `wikipedia_screenshot.png`
- `header_screenshot.png`
- `failure_screenshot.png`
- `wikipedia.png`
- `google.png`
- `python.png`
- `website_header.png`

### Lab 07 – Form Validation Testing

Testing required fields, email formats, phone numbers, and password confirmation.

**Topics:**
- Required field validation.
- Email format validation.
- Browser validation messages.
- CSS border-color inspection.
- Phone number input validation.
- Password confirmation validation.
- Checking error messages.

**Python Files:**
- `Exercise_1_Required_Field.py`
- `Exercise_2_Email_Validation.py`
- `Task_19_Required_Fields.py`
- `Task_20_Phone_Validation.py`
- `Task_21_Password_Confirmation.py`

**Note:** Task 21 uses a locally created HTML registration form for demonstrating mismatched password validation. It is not performed on the DemoQA practice form.

---

## 📂 Project Structure

The repository can be organized as follows:

```text
Software-Quality-Engineering-Labs/
│
├── README.md
│
├── Lab_03_Form_Elements/
│   ├── Task_1_Text_Input.py
│   ├── Task_2_Checkbox_Radio.py
│   ├── Exercise_3_Registration_Form.py
│   ├── Exercise_4_Checkbox_State.py
│   ├── Exercise_5_Radio_Button.py
│   └── Exercise_6_Dropdown_Selection.py
│
├── Lab_04_JavaScript_Alerts/
│   └── Lab_JavaScript_Alerts.py
│
├── Lab_05_Selenium_Waits/
│   ├── Exercise_1_Implicit_Wait.py
│   ├── Exercise_2_Explicit_Wait.py
│   ├── Task_1_Dynamic_Buttons.py
│   └── Task_2_Compare_Waits.py
│
├── Lab_06_Screenshots/
│   ├── Exercise_1_Browser_Screenshot.py
│   ├── Exercise_2_Element_Screenshot.py
│   ├── Exercise_3_Test_Failure.py
│   ├── Task_1_Three_Websites.py
│   ├── Task_2_Header_Screenshot.py
│   └── Task_3_Timestamped_Failure.py
│
└── Lab_07_Form_Validation/
    ├── Exercise_1_Required_Field.py
    ├── Exercise_2_Email_Validation.py
    ├── Task_19_Required_Fields.py
    ├── Task_20_Phone_Validation.py
    └── Task_21_Password_Confirmation.py
```

*Note: Lab 01 and Lab 02 may contain additional files depending on the practical work completed.*

---

## 🎯 Learning Outcomes

By completing these practical labs, I have learned how to:

- Automate browser operations using Selenium WebDriver.
- Locate and interact with different web elements.
- Handle text fields, checkboxes, radio buttons, and dropdowns.
- Work with JavaScript alerts and prompts.
- Implement implicit and explicit waits.
- Capture browser and element screenshots.
- Automate basic form validation testing.
- Inspect CSS properties and browser validation messages.
- Use Python unittest for basic automated testing.

## 👨‍🎓 Student Information

**Course:** Software Quality Engineering  
**University:** Sindh Madressatul Islam University (SMIU)  
**Program:** BS Computer Science  
**Practical Tools:** Python, Selenium WebDriver, Google Chrome

---

## 📌 Conclusion

This repository demonstrates practical implementation of software testing concepts through Selenium WebDriver and Python. These exercises provide hands-on experience with browser automation, web element interaction, validation testing, and automated test evidence collection.