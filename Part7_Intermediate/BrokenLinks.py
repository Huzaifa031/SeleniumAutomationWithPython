from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import requests



driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
print("Browser Opened")

#maximise browser window
driver.maximize_window()
print("Browser Maximised")


# Open url
driver.get("https://practice.expandtesting.com/")
print("URL Opened")

time.sleep(3)

links = driver.find_elements(By.TAG_NAME, "a")

for link in links:
    url = link.get_attribute("href")

    response = requests.head(url)

    if response.status_code >= 400:
        print("Broken link")
    
    else:
        print("Valid link")

print(f"Total links found: {len(links)}")