from selenium import webdriver
# Import by
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get("https://www.saucedemo.com/")

driver.maximize_window()

#Enter username
username = driver.find_element(By.ID, "user-name")
username.send_keys("standard_user")

#Enter password
password = driver.find_element(By.ID, "password")
password.send_keys("secret_sauce")

time.sleep(2)

#click on button
login_btn = driver.find_element(By.ID, "login-button")
login_btn.click()

# time.sleep(3)


prod_1 = driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack")
prod_1.click()

prod_2 = driver.find_element(By.ID, "add-to-cart-test.allthethings()-t-shirt-(red)")
prod_2.click()

time.sleep(3)

Click_On_Cart = driver.find_element(By.ID, "shopping_cart_container")
Click_On_Cart.click()



Click_On_Checkout = driver.find_element(By.XPATH, ("//*[@id='checkout']"))
Click_On_Checkout.click()

time.sleep(4)


First_name = driver.find_element(By.ID, "first-name")
First_name.send_keys("huzaifa")


Last_name = driver.find_element(By.ID, "last-name")
Last_name.send_keys("Saleem")


postal_code = driver.find_element(By.ID, "postal-code")
postal_code.send_keys("3244")


Continue_btn = driver.find_element(By.ID, "continue")
Continue_btn.click()

time.sleep(4)

Finish_btn = driver.find_element(By.ID, "finish")
Finish_btn.click()

time.sleep(4)

driver.quit()