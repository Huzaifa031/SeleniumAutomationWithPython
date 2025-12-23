# ------------------ Interacting with elements      {ALways use unique locators} -- 1hr.37
# Find_element_by_id, name, xpath, class_name()

# XPATH is reliable
# //tagname(input)[@id or name = 'user-name']     (Method for creating XPATH)


# FindElementById, By.Name
# By.XPath (XML Path language)We use it when other locators are failing to locate element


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

#Locate Username by element: (ID)
# username = driver.find_element(By.ID, "user-name" )
# username = driver.find_element(By.NAME, "user-name")

#Enter Username
# username.send_keys("standard_user")
# time.sleep(2)

# Using And condition:
# If the element have similar att. than in that scenario we use AND condition


# username = driver.find_element(By.XPATH, "//input[@type='text' and @id='user-name']")


# BY TAG NAME: USe this when you want to interact with the first element of specific tag
username = driver.find_element(By.TAG_NAME, "input")

username.send_keys("standard_user")

# password = driver.find_element(By.ID, "password")
password = driver.find_element(By.XPATH, "//input[@name='password']") 

# We can use OR condition as well:

# password = driver.find_element(By.XPATH, "//input[@type='pass' or @name='password']") 

password.send_keys("secret_sauce")
time.sleep(2)

btn = driver.find_element(By.XPATH, '//*[@id="login-button"]')

btn.click()
time.sleep(2)


# Add to cart

# Using contains() for partial matches

# add_to_cart = driver.find_element(By.XPATH, "//button[contains(@id, 'sauce-labs-bolt-t-shirt')]")
# add_to_cart.click()


# Using classname

# add_to_cart = driver.find_element(By.CLASS_NAME, "btn_inventory")
# add_to_cart.click()

# time.sleep(5)

# Text method: 
# open_prod = driver.find_element(By.XPATH, "//div[text()='Sauce Labs Fleece Jacket']")

# Using contains and text():
# open_prod = driver.find_element(By.XPATH, "//div[contains(text(), 'Labs Fleece Jacket')]")



# Find product link | using sauce labs backpack using BY LINK TXT:

# This method is used to locate a link using exact text of the link

# open_prod = driver.find_element(By.LINK_TEXT, "Sauce Labs Backpack")

# BY Partial linktext

open_prod = driver.find_element(By.PARTIAL_LINK_TEXT, "Backpack")
open_prod.click()


time.sleep(4)

driver.quit()


