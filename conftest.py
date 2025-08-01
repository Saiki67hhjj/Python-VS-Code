# conftest.py

import pytest
from selenium import webdriver

@pytest.fixture(scope="function")
def driver():
    # 👉 This uses system-installed ChromeDriver (no webdriver_manager)
    driver = webdriver.Chrome()  # Assumes chromedriver is in PATH or same folder
    driver.maximize_window()
    yield driver
    input(" Waiting... Press Enter to close")

    
 #pytest -s tests/test_amazon_home.py
# pytest tests/test_amazon_home.py #
