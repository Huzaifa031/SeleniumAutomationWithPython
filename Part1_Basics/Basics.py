# DOM is a blue print of your webpage, like tree it has root, branch and node

# How to Naviagte a browser:
# a) Opening a browser
# b) Navigating URLS:

# ------------------ Navigation
# get(url) ---- Opens Urls in the browser 
# back(): ---- Goes baack to the previous page n browser
# forward(): ---- Goes back to next page
# refresh(): ---- Refresh current page

# ------------------ Interacting with elements 
# Find_element_by_id, name, xpath, class_name()


# ------------------ Browser Management
# maximize_window()
# minimize window()

# quit()


from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get("https://www.google.com")
driver.maximize_window()
time.sleep(2)

driver.get("https://youtube.com")
time.sleep(2)

driver.back()
time.sleep(2)

driver.forward()
time.sleep(2)

driver.refresh()
time.sleep(2)

driver.quit()