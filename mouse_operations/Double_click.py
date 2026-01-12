from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time

driver = webdriver.Chrome()
driver.maximize_window()

# 1️ Load a page that contains a double‑click button
driver.get("https://demoqa.com/buttons")
time.sleep(2)                     # give the page a moment to settle

# 2️  Locate the double‑click target
double_click_btn = driver.find_element(By.ID, "doubleClickBtn")

# 3️  Perform the double‑click
ActionChains(driver).double_click(double_click_btn).perform()
time.sleep(3)                     # wait for the UI to react

# 4️ Verify the result – the page shows a message under the button
result = driver.find_element(By.ID, "doubleClickMessage").text
assert result == "You have done a double click", "Expected double‑click message, got: " + result

print(" Double‑click worked as expected.")
driver.quit()