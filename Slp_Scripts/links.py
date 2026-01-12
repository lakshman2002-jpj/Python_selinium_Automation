from selenium import webdriver
import time
from selenium.webdriver.common.by import By
driver =webdriver.Chrome()

driver.maximize_window()
time.sleep(2)

driver.get("https://the-internet.herokuapp.com/")
time.sleep(2)

#click link
#driver.find_element(By.LINK_TEXT,"A/B Testing").click()
#driver.find_element(By.PARTIAL_LINK_TEXT,"Testing").click()

#find number of links in page 

#links= driver.find_elements(By.TAG_NAME,"a")
links= driver.find_elements(By.XPATH,"//*[@id='content']/ul")

print("total links in the page:",len(links))

#print all links names

for link in links:
    print(link.text)

#the specific name search that related links name only print

search_word = "File"
links = driver.find_elements(By.TAG_NAME, "a")

for link in links:
    if search_word in link.text:
        print("Link: " + link.text)

