from selenium import webdriver
import time
from selenium.webdriver.common.by import By
driver =webdriver.Chrome()

driver.maximize_window()
time.sleep(2)

#driver.get("https://the-internet.herokuapp.com/basic_auth")

#syntax: https://username:password@URL

driver.get("https://admin:admin@the-internet.herokuapp.com/basic_auth")
time.sleep(5)