# https://duckduckgo.com/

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
driver.get("https://duckduckgo.com/")
print("URL Opened")


# Use Explicit Wait to locate the search box:
wait = WebDriverWait(driver, 10)
search_bar = wait.until(EC.presence_of_element_located((By.ID, "searchbox_input")))

# Enter search keyword
search_bar.send_keys("Selenium")

#Press Enter key
search_bar.send_keys(Keys.RETURN)

Sel = wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="r1-0"]/div[3]/h2/a/span')))
Sel.click()

time.sleep(5)

#Close browser
driver.quit()


