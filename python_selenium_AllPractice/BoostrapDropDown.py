from selenium import webdriver

import time
from selenium.webdriver.common.by import By

driver =webdriver.Chrome()
driver.implicitly_wait(10)
driver.maximize_window()

driver.get("https://www.dummyticket.com/")

# 1️  Click “Buy Ticket”
driver.find_element(By.XPATH, "//a[contains(text(),'Buy Ticket')]").click()
time.sleep(2)

driver.find_element(By.XPATH, "//*[@id='select2-billing_country-container']").click()
time.sleep(2)
countrieslist=driver.find_elements(By.XPATH, "//ul[@id='select2-billing_country-results']/li")

print(len(countrieslist)) #250

for country in countrieslist:
    if country.text=="india":
        country.click()
        break

print(country.text)
