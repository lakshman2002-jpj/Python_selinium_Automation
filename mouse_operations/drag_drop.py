from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time

driver = webdriver.Chrome()
driver.maximize_window()

# Open a stable drag‑and‑drop demo
driver.get("https://jqueryui.com/droppable/")
time.sleep(2)

# Switch to the iframe that contains the demo
driver.switch_to.frame(driver.find_element(By.CSS_SELECTOR, "iframe.demo-frame"))

# Locate source and target
source = driver.find_element(By.ID, "draggable")
target = driver.find_element(By.ID, "droppable")

# Perform drag‑and‑drop
ActionChains(driver).drag_and_drop(source, target).perform()
time.sleep(1)

# Verify the result
result_text = target.text
assert result_text == "Dropped!", "Expected 'Dropped!' but got: " + result_text

print("Drag-and-drop succeeded.")
driver.quit()
