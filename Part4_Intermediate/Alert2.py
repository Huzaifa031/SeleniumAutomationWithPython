from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.maximize_window()

driver.get("http://uitestingplayground.com/alerts/")
print("URL Opened")

################################## SIMPLE ALERT !!!!!!!

# SIMPLE ALERT
alert_Button = driver.find_element(By.ID, "alertButton")
alert_Button.click()
time.sleep(2)

simple_alert = driver.switch_to.alert
print("Simple alert message:", simple_alert.text)
simple_alert.accept()

time.sleep(2)

################################# CONFIRM ALERT
confirm_alert_Button = driver.find_element(By.ID, "confirmButton")
confirm_alert_Button.click()
time.sleep(2)

confirm_alert = driver.switch_to.alert
print("Confirm alert message:", confirm_alert.text)

# TO click on OK
confirm_alert.accept()
# To click on cancel
# confirm_alert.dismiss()
