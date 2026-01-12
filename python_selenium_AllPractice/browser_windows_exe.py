from selenium import webdriver
import time
from selenium.webdriver.common.by import By
driver =webdriver.Chrome()

driver.maximize_window()
time.sleep(2)


driver.get("https://testautomationpractice.blogspot.com/")
time.sleep(2)
#only parent window id
# windowid=driver.current_window_handle
# print("parent window id:",windowid)

wind=driver.find_element(By.XPATH,"//input[@id='Wikipedia1_wikipedia-search-input']")
wind.send_keys("selenium")
driver.find_element(By.XPATH,"//input[@type='submit']").click()
time.sleep(2)

#opening first selenium link

parent=driver.find_element(By.LINK_TEXT,"Selenium")
parent.click()
time.sleep(2)
windowsID = driver.window_handles

parentwindowID = windowsID[0]
childwindowID1 = windowsID[1]

driver.switch_to.window(parentwindowID)
print("parent window title:",driver.title)
time.sleep(2)
driver.switch_to.window(childwindowID1)
print("child1 window title:",driver.title)
time.sleep(2)

#opening secound selenium in biology

driver.find_element(By.PARTIAL_LINK_TEXT,"biology").click()
time.sleep(2)
windowsID = driver.window_handles

childwindowID2 = windowsID[1]

driver.switch_to.window(childwindowID2)
print("child2 window title:",driver.title)
time.sleep(2)

#opening 3rd link Selenium (software)

driver.find_element(By.PARTIAL_LINK_TEXT,"(software)").click()

time.sleep(2)
windowsID = driver.window_handles

childwindowID3 = windowsID[1]

driver.switch_to.window(childwindowID3)
print("child3 window title:",driver.title)
time.sleep(2)

#oprning 4th link Selenium disulfide

child5=driver.find_element(By.PARTIAL_LINK_TEXT,"disulfide")
child5.click()
time.sleep(2)
windowsID = driver.window_handles

childwindowID4 = windowsID[1]

driver.switch_to.window(childwindowID4)
print("child4 window title:",driver.title)
time.sleep(2)

#opening 5th link Selenium dioxide

child5=driver.find_element(By.PARTIAL_LINK_TEXT,"dioxide")
child5.click()
time.sleep(2)

windowsID = driver.window_handles
childwindowID5 = windowsID[1]

driver.switch_to.window(childwindowID5)
print("child5 window title:",driver.title)
time.sleep(2)

driver.quit()

