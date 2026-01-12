from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
driver =webdriver.Chrome()

driver.maximize_window()
time.sleep(2)


# driver.get("https://demo.nopcommerce.com/")
# time.sleep(2)
# regilink=Keys.CONTROL+Keys.RETURN
# driver.find_element(By.LINK_TEXT,"Register").send_keys(regilink)

#new tab opens a new tab and switchs to new tab
# driver.get("https://demo.nopcommerce.com/")
# driver.switch_to.new_window("tab")
# driver.get("https://orangehrm.com/")

#new tab opens a new tab and switchs to new browser window
driver.get("https://demo.nopcommerce.com/")
driver.switch_to.new_window("window")
driver.get("https://orangehrm.com/")



time.sleep(2)
