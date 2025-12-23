from selenium import webdriver
# Import by
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get("https://practice.expandtesting.com/login")
driver.maximize_window()

username = driver.find_element(By.ID, 'username')
username.send_keys("practice")

password = driver.find_element(By.ID, 'password')
password.send_keys("SuperSecretPassword!")

time.sleep(2)

login_btn = driver.find_element(By.ID, "submit-login")
login_btn.click()

time.sleep(3)
driver.quit()