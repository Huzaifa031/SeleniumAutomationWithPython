from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time



driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.maximize_window()

driver.get("https://practice-automation.com/modals/")
print("URL Opened")

time.sleep(2)

########################################################### Simple modal
# simple_modal = driver.find_element(By.ID, "simpleModal")

# simple_modal.click()

# time.sleep(2)

# close_simple_modal = driver.find_element(By.XPATH, "//*[@id='popmake-1318']/button")
# close_simple_modal.click()

########################################################## Form Modal:

form_modal = driver.find_element(By.ID, "formModal")
form_modal.click()

name = driver.find_element(By.ID, "g1051-name")
name.send_keys("huzzu")

email = driver.find_element(By.ID, "g1051-email").send_keys("Huzaifa@gmail.com")

message = driver.find_element(By.ID, "contact-form-comment-g1051-message")
message.send_keys("Text")

submit_btn = driver.find_element(By.CLASS_NAME, "pushbutton-wide")


time.sleep(5)
driver.quit()