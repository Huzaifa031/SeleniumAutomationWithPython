from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
from selenium.webdriver.common.by import By

#Initiate webdriver:
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.maximize_window()

#Open URL:
driver.get("https://dmytro-ch21.github.io/html/web-elements.html")


#fetch window title
print("Window title:", driver.title)
print("Url:", driver.current_url)


#Checkboxes

# Ford_checkbox = driver.find_element(By.ID, "option1")

# if not Ford_checkbox.is_selected():
#     Ford_checkbox.click()

# BMW_checkbox = driver.find_element(By.ID, "option2")
# if not BMW_checkbox.is_selected():
#     BMW_checkbox.click()

# # Verify selection 
# print("Is ford selected:", Ford_checkbox.is_selected())
# print("Is BMW selected:", BMW_checkbox.is_selected())


checkboxes = driver.find_elements(By.XPATH, "//input[@type='checkbox']")

for checkbox in checkboxes:
    checkbox.click()


time.sleep(5)

driver.quit()