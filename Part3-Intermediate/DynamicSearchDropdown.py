from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.maximize_window()

driver.get("https://www.google.com/")

# locate the search box and type selenium

search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("selenium")


#pause for suggestions to load
time.sleep(2)

#Find all suggestions 
suggestions = driver.find_elements(By.XPATH, "//ul[@role='listbox']//li")

for suggestion in suggestions:
    print(suggestion.text)


time.sleep(3)