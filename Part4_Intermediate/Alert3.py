from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()

driver.get("http://uitestingplayground.com/alerts/")
print("URL Opened")

# Find and click the prompt alert button
prompt_alert_button = driver.find_element(By.ID, "promptButton")
prompt_alert_button.click()
print("Prompt alert opened!")

# Switch focus to the prompt alert
prompt_alert = driver.switch_to.alert

# Print alert message
print("Prompt alert message:", prompt_alert.text)

time.sleep(2)  # Wait for visibility

# Enter text in the prompt alert
prompt_alert.send_keys("Hello Selenium!")
print("Entered text in prompt alert.")

time.sleep(2)  # Wait to see input

# Accept the prompt alert
prompt_alert.accept()
print("Prompt alert accepted!")
time.sleep(3)

second_alert = driver.switch_to.alert
print("second alert message you entered:", second_alert.text)

time.sleep(3)
second_alert.accept()
# OR dismiss the alert instead of accepting
# prompt_alert.dismiss()
# print("Prompt alert dismissed!")


#close browser
driver.quit()