from outcome import Value
from selenium import webdriver
import time
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

time.sleep(3)
driver.get("https://practicetestautomation.com/practice-test-login/")
driver.maximize_window()
time.sleep(2)
driver.find_element(By.ID,"username").send_keys("student")
driver.find_element(By.ID,"password").send_keys("Password123")
driver.find_element(By.ID,"submit").click()
time.sleep(2)
home_value = "Logged In Successfully"
home_page_value = driver.find_element(By.XPATH,"//h1[@class='post-title']")
#print(home_page_value.text)
if home_page_value.text == home_value:
    print("logged in successfully")
else:
    print("message incorrect")

time.sleep(2)

#assinment1

#log out to the page

logout_value = "Log out"
home_page_value2 = driver.find_element(By.XPATH,"//a[@class='wp-block-button__link has-text-color has-background has-very-dark-gray-background-color']")

if home_page_value.text == home_value:
    print("Log out successfully")
     
else:
    print("message incorrect")

#assinment2

#user name invalid valid password

'''
driver.find_element(By.ID,"username").send_keys("students")
driver.find_element(By.ID,"password").send_keys("Password123")
driver.find_element(By.ID,"submit").click()
time.sleep(2)

invalid=driver.find_element(By.XPATH,"//div[@id='error']")

print(invalid.text)
value= "Your username is invalid!"
if invalid.text == value:
    print("yes its working:",value)
else:
    print("its not working")
'''

# valid username password invalid
'''
driver.find_element(By.ID,"username").send_keys("student")
driver.find_element(By.ID,"password").send_keys("Password1")
driver.find_element(By.ID,"submit").click()
time.sleep(2)

invalid=driver.find_element(By.XPATH,"//div[@id='error']")

#print(invalid.text)
value= "Your password is invalid!"
if invalid.text == value:
    print("yes its working:",value)
else:
    print("its not working")
'''

#blank username and valid password 
'''
driver.find_element(By.ID,"username").send_keys(" ")
driver.find_element(By.ID,"password").send_keys("Password123")
driver.find_element(By.ID,"submit").click()
time.sleep(2)

invalid=driver.find_element(By.XPATH,"//div[@id='error']")

# print(invalid.text)
value= "Your username is invalid!"
if invalid.text == value:
    print("yes its working:",value)
else:
    print("its not working")
'''
#valid username and blank password 

'''
driver.find_element(By.ID,"username").send_keys("student")
driver.find_element(By.ID,"password").send_keys(" ")
driver.find_element(By.ID,"submit").click()
time.sleep(2)

invalid=driver.find_element(By.XPATH,"//div[@id='error']")

# print(invalid.text)
value= "Your password is invalid!"
if invalid.text == value:
    print("yes its working:",value)
else:
    print("its not working")


'''

driver.quit()
