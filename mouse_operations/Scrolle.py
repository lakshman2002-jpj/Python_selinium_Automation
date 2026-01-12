
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.countries-ofthe-world.com/flags-of-the-world.html")
time.sleep(3)

# 1.scroll down page by pixel
# driver.execute_script("window.scrollBy(0, 3000);")
# time.sleep(1)                     # give the browser a moment

# # Get the current vertical scroll position
# y_offset = driver.execute_script("return window.pageYOffset;")
# print("Number of pixels moved:", y_offset)

# time.sleep(2)

# 2 scroll down page till the element is visible

# flag = driver.find_element(By.XPATH, "//img[@alt='Flag of India']")
# driver.execute_script("arguments[0].scrollIntoView();", flag)
# value = driver.execute_script("return window.pageYOffset;")
# print("Number of pixels moved:", value)  

# time.sleep(2)

#3 scroll down page till end 
driver.execute_script("window.scrollBy(0,document.body.scrollHeight)")
value=driver.execute_script("return window.pageYOffset;")
print("number of pixels moved:",value)  #number of pixels moved: 9595.2001953125

time.sleep(3)
#scroll up to starting position
driver.execute_script("window.scrollBy(0,-document.body.scrollHeight)")
value=driver.execute_script("return window.pageYOffset;")
print("number of pixels moved:",value)  #number of pixels moved: 0

time.sleep(2)
