from selenium import webdriver
import time
from selenium.webdriver.common.by import By
driver =webdriver.Chrome()

driver.maximize_window()
time.sleep(2)
 
driver.get("https://testautomationpractice.blogspot.com/")

#select specific checkbox
# checkbox1=driver.find_element(By.XPATH,"//input[@id='sunday']")

# checkbox1.click()


# checkbox=driver.find_elements(By.XPATH,"//input[@type='checkbox' and contains(@id,'day')]")
# for cb in checkbox:
#     print(cb.get_attribute("id"))


#select all checkboxes

#checkboxes=driver.find_elements(By.XPATH,"//input[@type='checkbox' and contains(@id,'day')]")
#checkboxes.click()

#print(len(checkboxes))

#approch1
# for i in checkboxes:
#     i.click()

#approch2
# for i in range(len(checkboxes)):
#     checkboxes[i].click()
#     time.sleep(2)

#select multiple checkboxs by choice
#checkboxes=driver.find_elements(By.XPATH,"//input[@type='checkbox' and contains(@id,'day')]")

# for cb in checkboxes:
#     weekname=cb.get_attribute("id")
#     if weekname=='monday' or weekname=='sunday' or weekname=='friday':
#         cb.click()

#select last 2 checkboxes
# checkboxes = driver.find_elements(By.XPATH, "//input[@type='checkbox' and contains(@id,'day')]")

# for cd in range(len(checkboxes) - 2, len(checkboxes)):
#     checkboxes[cd].click()

#select first 4 checkboxes
# checkboxes = driver.find_elements(By.XPATH, "//input[@type='checkbox' and contains(@id,'day')]")

# for cd in range(len(checkboxes) - 4):
#     checkboxes[cd].click()

#select first 2 checkboxes
# checkboxes = driver.find_elements(By.XPATH, "//input[@type='checkbox' and contains(@id,'day')]")

# for cd in range(len(checkboxes)):
#     if cd <2:
#         checkboxes[cd].click()


#deselect all selected checkboxes
# checkboxes=driver.find_elements(By.XPATH,"//input[@type='checkbox' and contains(@id,'day')]")
# for i in range(len(checkboxes)):
#     checkboxes[i].click()
#     time.sleep(2)

# for checkbox in checkboxes:
#     if checkbox.is_selected():

#         checkbox.click()




time.sleep(5)