# tests/test_amazon_home.py
from pages.AmazonHomePage import AmazonHomePage

def test_amazon_homepage_tagline(driver):
    amazon = AmazonHomePage(driver)
    amazon.open_amazon()
   
    
    amazon.click_continue_button()
 #   input(" Waiting... Press Enter to close")
    amazon.dismiss_popup()
    amazon.entertext()
    amazon.validate_price_is_expected()
    amazon.click_alexa_checkbox()
 #   input("Waiting... Press Enter to close")
    
