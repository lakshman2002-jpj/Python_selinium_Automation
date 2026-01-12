from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demo.nopcommerce.com/")
time.sleep(2)                     # let the page load

# 1️ initial cookies
cookies = driver.get_cookies()
print("size of cookies:", len(cookies))          # → 3

# 2️ add a new cookie with the correct domain/path
driver.add_cookie({
    "name":  "MyCookie",
    "value": "123456",
    "domain": ".nopcommerce.com",   # match the site’s domain
    "path": "/"                     # default path
})

cookies = driver.get_cookies()
print("size of cookies after adding new one:", len(cookies))   # → 4

# 3️ delete the cookie we just added
driver.delete_cookie("MyCookie")

cookies = driver.get_cookies()
print("size of cookies after deleted one:", len(cookies))     # → 3

driver.delete_all_cookies()
cookies=driver.get_cookies()
print("size of cookies after deleted one:",len(cookies))
driver.quit()

