from selenium import webdriver
from selenium.webdriver.common.by import By
import time


chrome_browser = webdriver.Chrome()

# Open a website
chrome_browser.get("https://automationintesting.com/selenium/testpage/")

print("Title:", chrome_browser.title)
chrome_browser.maximize_window()

# Return true if the page title is equal to the string
print('is "Selenium Test Page" the webpage title?')
print("Selenium Test Page" in chrome_browser.title)

# Select element by id
submit_button = chrome_browser.find_element(By.ID, "submitbutton")
print(submit_button.get_attribute("innerHTML"))

firstname_inputfield = chrome_browser.find_element(By.ID, "firstname")
firstname_inputfield.clear()  # clear text in the input field
firstname_inputfield.send_keys("This is my name.")  # write in the input field

# Simulate human speed
time.sleep(3)

input("Hit Enter to continue.")
submit_button.click()
input("Hit Enter to close the test. ")
