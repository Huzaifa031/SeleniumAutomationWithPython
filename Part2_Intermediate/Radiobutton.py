from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
from selenium.webdriver.common.by import By

#Initiate webdriver:
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.maximize_window()

#Open URL:
driver.get("https://dmytro-ch21.github.io/html/web-elements.html")


#fetch window title
print("Window title:", driver.title)
print("Url:", driver.current_url)

BMW_radio = driver.find_element(By.ID, "radio2")
BMW_radio.click()


Tesla_radio = driver.find_element(By.ID, "radio4")
Tesla_radio.click()

time.sleep(4)

print("Is BMW Selected: ", BMW_radio.is_selected())
print("Is Tesla Selected: ", Tesla_radio.is_selected())