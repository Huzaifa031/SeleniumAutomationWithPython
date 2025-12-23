# https://duckduckgo.com/

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
from selenium.webdriver.common.keys import Keys



driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
print("Browser Opened")

#maximise browser window
driver.maximize_window()
print("Browser Maximised")


# Add Wait for 10 seconds

driver.implicitly_wait(5)

# Open url
driver.get("https://duckduckgo.com/")
print("URL Opened")

# Find search box
search_bar = driver.find_element(By.ID, "searchbox_input")

# Enter search keyword
search_bar.send_keys("Selenium")

#Press Enter key
search_bar.send_keys(Keys.RETURN)

time.sleep(5)

#Close browser
driver.quit()