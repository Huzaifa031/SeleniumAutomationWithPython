# Find Elements

from selenium import webdriver
# Import by
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.maximize_window()

#Navigate to site
driver.get("https://www.saucedemo.com")
time.sleep(2)


#find all input fields (Username & Password) using find_elements()
input_fields = driver.find_elements(By.TAG_NAME, "input")

# find index of username and password

# print(input_fields[0].get_attribute('id'))
# print(input_fields[1].get_attribute('id'))
# print(input_fields[2].get_attribute('id'))


# This loop is used to iterate through attributes
# index = 0
# for field in input_fields:
#     print(f"Index:{index}: {field.get_attribute('id')}")
#     index = index+1

#enter username
input_fields[0].send_keys("standard_user")

#enter password
input_fields[1].send_keys("secret_sauce")

# click login
input_fields[2].click()
time.sleep(3)

# print(len(input_fields))





# #Locate Username by element

# username = driver.find_element(By.NAME, "user-name")

driver.quit()
