from selenium import webdriver
import time
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

time.sleep(3)


#driver.get("https://rahulshettyacademy.com/AutomationPractice/")

#time.sleep(3)

#selecting single check box
'''
checkboxe = driver.find_elements(By.XPATH, "//*[@type='checkbox']")
for i in checkboxe:

    if i.get_attribute('value') == 'option2':

        i.click()

'''
# Select all checkboxes

'''
checkboxes = driver.find_elements(By.XPATH, "//input[@type='checkbox']")
for checkbox in checkboxes:
    checkbox.click()

print("Selected " + str(len(checkboxes)) + " checkboxes")
time.sleep(2)
# disselect the all checkboxes

for checkbox in checkboxes:
    checkbox.click()

print("All checkboxes deselected")

'''
#elample

driver.get("https://the-internet.herokuapp.com/")

time.sleep(3)
driver.find_element(By.LINK_TEXT,"Checkboxes").click()
#checkboxe = driver.find_elements(By.XPATH, "//*[@type='checkbox']")


# for i in checkboxe:

#     if i.get_attribute('value') == ' checkbox 1':

#         i.click()
#select all checkboxs

checkboxe = driver.find_elements(By.XPATH, "//input[@type='checkbox']")
'''
for cb in checkboxe:
    cb.click()

print("selected:" +str(len(checkboxe)) + " checkboxes")
#deselected all checkboxs

for cb in checkboxe:
    cb.click()

print("All checkboxes deselected")
'''

time.sleep(2)

driver.quit()