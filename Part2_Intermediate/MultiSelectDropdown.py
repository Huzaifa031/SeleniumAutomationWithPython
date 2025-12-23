#import required libraries
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
from selenium.webdriver.support.ui import Select 

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()

driver.get("https://dmytro-ch21.github.io/html/web-elements.html")


# Locate multiselect
multiselect = Select(driver.find_element(By.ID, "multiSelect"))

if multiselect.is_multiple:
    print("true")
else: 
    print("false")

multiselect.select_by_visible_text("Volvo")
multiselect.select_by_visible_text("Audi")
multiselect.select_by_visible_text("Saab")

time.sleep(3)

multiselect.deselect_by_visible_text("Volvo")
time.sleep(3)

selected_options = multiselect.all_selected_options
for option in selected_options:
    print("Selected options:", option.text)