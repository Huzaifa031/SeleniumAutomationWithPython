from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()

driver.get("https://dmytro-ch21.github.io/html/web-elements.html")

dropdown = driver.find_element(By.ID, "custom-select")

# Using JS to scroll the webpage and make dropdown visible
driver.execute_script("arguments[0].scrollIntoView(true);", dropdown)

time.sleep(3)

dropdown.click()

# Find option Red
optionRed = driver.find_element(By.XPATH, "//div[@class='custom-options']/div[text()='Red']")
optionRed.click()

time.sleep(2)

dropdown.click()

# Find option Blue
optionBlue = driver.find_element(By.XPATH, "//div[@class='custom-options']/div[text()='Blue']")
optionBlue.click()


time.sleep(3)
driver.quit()
