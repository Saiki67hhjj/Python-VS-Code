import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from pages.facebook_login_page import FacebookLoginPage

def test_facebook_login():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.get("https://www.facebook.com/")
    driver.maximize_window()
    time.sleep(2)

    login = FacebookLoginPage(driver)
    login.enter_email("testuser123@gmail.com")
    login.enter_password("fakepassword123")

    assert driver.title.__contains__("Facebook")
    print("✅ Email & password entered successfully")
   # driver.quit()
