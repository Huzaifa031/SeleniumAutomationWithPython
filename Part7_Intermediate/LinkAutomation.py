from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
print("Browser Opened")

#maximise browser window
driver.maximize_window()
print("Browser Maximised")


# Open url
driver.get("https://practice.expandtesting.com/")
print("URL Opened")

# delay of 3 sec to load page properly
time.sleep(3)

# link = driver.find_element(By.LINK_TEXT, "Test Login Page")
partial_link = driver.find_element(By.PARTIAL_LINK_TEXT, "Login Page")

partial_link.click()    