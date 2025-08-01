import time
from pages.facebook_login_page import FacebookLoginPage

def test_facebook_login1(setup_browser):  # Injected from conftest.py
    driver = setup_browser
    driver.get("https://www.facebook.com/")
    time.sleep(2)

    login = FacebookLoginPage(driver)
    login.enter_email("testuser123@gmail.com")
    login.enter_password("fakepassword123")

    assert "Facebook" in driver.title
    time.sleep(2)
