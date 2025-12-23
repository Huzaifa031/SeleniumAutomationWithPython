from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time



driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.maximize_window()

driver.get("https://demo.guru99.com/V4/")
print("URL Opened")

#find login button
login_btn = driver.find_element(By.NAME, "btnLogin")

login_btn.click()
alert = driver.switch_to.alert

alert.accept()

time.sleep(3)

driver.quit()