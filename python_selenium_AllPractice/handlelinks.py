from selenium import webdriver
import time
from selenium.webdriver.common.by import By
driver =webdriver.Chrome()

driver.maximize_window()
time.sleep(2)

driver.get("https://demo.nopcommerce.com/")
time.sleep(2)
#click on link

driver.find_element(By.LINK_TEXT,"Digital downloads").click()
#driver.find_element(By.PARTIAL_LINK_TEXT,"Digital").click()

#find number of links on the page

#links= driver.find_elements(By.TAG_NAME,"a")
# links= driver.find_elements(By.XPATH,"//a") #total linkes are: 72 using xpath
# print("total linkes are:",len(links))  #total linkes are: 81 usong tag name

#print all the links names
# for link in links:
#     print(link.text) #it will print all the link names

time.sleep(5)