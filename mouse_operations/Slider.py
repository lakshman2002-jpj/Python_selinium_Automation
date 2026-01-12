from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time

driver = webdriver.Chrome()
driver.maximize_window()

# 1️ Load the demo page
driver.get("https://jqueryui.com/slider/#range")
time.sleep(3)                     # give the page a moment to load

# 2️ Switch into the demo iframe
driver.switch_to.frame(driver.find_element(By.CSS_SELECTOR, "iframe.demo-frame"))

# 3️ Locate the slider and its two handles
slider = driver.find_element(By.ID, "slider-range")
min_handle = slider.find_element(By.XPATH, "//span[1]")
max_handle = slider.find_element(By.XPATH, "//span[2]")

# 4️ Print initial locations
print("Location of sliders Before moving........")
print(min_handle.location)
print(max_handle.location)

# 5️ Move the handles
ActionChains(driver).drag_and_drop_by_offset(min_handle, 100, 0).perform()
time.sleep(1)
ActionChains(driver).drag_and_drop_by_offset(max_handle, -50, 0).perform()
time.sleep(1)

# 6️ Print locations after moving
print("Location of sliders After moving........")
print(min_handle.location)
print(max_handle.location)

# 7️ Read the displayed range (optional)
amount = driver.find_element(By.ID, "amount").get_attribute("value")
print("Slider range now:", amount)

driver.quit()
