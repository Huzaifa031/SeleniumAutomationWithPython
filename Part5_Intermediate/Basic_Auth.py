# Basic-Auth:
# https://the-internet.herokuapp.com/basic_auth
# To bypass it we can add username and password in the link

# Direct login:
# https://admin:admin@ the-internet.herokuapp.com/basic_auth

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time



driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

#maximise browser window
driver.maximize_window()

#open url
driver.get("https://admin:admin@the-internet.herokuapp.com/basic_auth")

#capture response of basic authentication

message = driver.find_element(By.TAG_NAME,"p").text

print("Response:", message)

#wait for 5 sec
time.sleep(5)

#close broswer
driver.quit()