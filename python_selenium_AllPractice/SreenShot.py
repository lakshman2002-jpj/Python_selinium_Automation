from selenium import webdriver
import os
import time
from selenium.webdriver.common.by import By

driver =webdriver.Chrome()
driver.implicitly_wait(10)
driver.maximize_window()

driver.get("https://www.dummyticket.com/")
time.sleep(2)

#driver.save_screenshot("C:\\selinium\\Python_selinium_Automation\\homepage.png")
#driver.save_screenshot(os.getcwd()+"\\homepage.png")
driver.get_screenshot_as_file(os.getcwd()+"\\homepage.png")
driver.quit()