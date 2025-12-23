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


# Select options by visible text, value and index
dropdown = Select(driver.find_element(By.ID, "carBrands"))

#Check if drop down is multi select:
if dropdown.is_multiple:
    print("This dropdown is multiselect")
else:
    print("It is not multiple")


dropdown.select_by_visible_text("Mercedes")
print("Selected option: ", dropdown.first_selected_option.text)


time.sleep(3)

dropdown.select_by_value("audi")
print("Selected option: ", dropdown.first_selected_option.text)

dropdown.select_by_index(1)
print("Selected option: ", dropdown.first_selected_option.text)