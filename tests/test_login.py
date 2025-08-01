from selenium import webdriver
import time
from pages.login_page import LoginPage

driver = webdriver.Chrome()
driver.get("https://www.google.com")  # Replace with actual login URL
driver.maximize_window()
time.sleep(2)

login = LoginPage(driver)
login.enter_username("your_username")
login.enter_password("your_password")
login.click_login()

print("Login Test Completed")
driver.quit()
