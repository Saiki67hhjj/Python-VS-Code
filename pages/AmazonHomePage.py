# pages/AmazonHomePage.py
import time
from selenium.webdriver.common.keys import Keys

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class AmazonHomePage:
    def __init__(self, driver):
        self.driver = driver

    def open_amazon(self):
        self.driver.get("https://www.amazon.com")

    def click_continue_button(self):
        # Wait up to 10 seconds until the button is clickable
        wait = WebDriverWait(self.driver, 10)
        continue_btn = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Continue shopping')]")))



        continue_btn.click()
    def dismiss_popup(self):
        wait = WebDriverWait(self.driver, 10)
        dismiss_button = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//input[@data-action-type='DISMISS']")))
        time.sleep(3)

    
        dismiss_button.click()
    def entertext(self):
        box = self.driver.find_element(By.XPATH,"//input[@aria-label='Search Amazon']")
        box.click()
        box.send_keys("mouse")
        box.send_keys(Keys.ENTER) 
    def validate_price_is_expected(self, expected="$10.16"):
        actual = self.driver.find_element(By.XPATH, "//span[text()='$10.16']").text
        assert actual == expected, f"❌ Price mismatch: got {actual}"
        print("✅ Price validated:", actual)
    
    def click_alexa_checkbox(self):
        xpath= "(//span[text()='Works with Alexa'])[last()]/preceding::input[@type='checkbox'][1]"
        wait = WebDriverWait(self.driver, 10)
        
        checkbox = wait.until(EC.presence_of_element_located((
            By.XPATH, xpath)))
    
        self.driver.execute_script("window.scrollBy(0, 2800);")
        checkbox = wait.until(EC.presence_of_element_located((By.XPATH,xpath)))
        time.sleep(2)
        self.driver.execute_script("arguments[0].click();", checkbox)

        #print("✅ Clicked on 'Works with Alexa'")

    
    
       # EC.element_to_be_clickable((By.XPATH, "//input[@name='continue']"))



        












