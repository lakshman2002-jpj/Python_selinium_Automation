from selenium import webdriver
import time
from selenium.webdriver.common.by import By
driver =webdriver.Chrome()

driver.maximize_window()
time.sleep(2)
#driver.get("https://demo.nopcommerce.com/")

#1)locate matching with single webelement

# element= driver.find_element(By.XPATH,"//input[@id='small-searchterms']")
# element.send_keys("Laptop")
# time.sleep(2)/

#2)locate matching with multiple webelement
'''
element=driver.find_elements(By.XPATH,"//div[@class='footer-menu__item']//a")
for ele in element:
    print(ele.text)
'''
#3)element not available then throw NoSuchElementException
'''
login_element=driver.find_element(By.LINK_TEXT,"log in")
login_element.click()
time.sleep(2)
'''
#1)locator matching with single webElement
'''
elements= driver.find_elements(By.XPATH,"//input[@id='small-searchterms']")
print(len(elements)) #1
elements[0].send_keys("smartphone")
'''
#2)locator matching with multiple webElements
'''
elements= driver.find_elements(By.XPATH,"//div[@class='footer-menu__item']//a")
print(len(elements)) #18
print(elements[0].text) #Sitemap
for ele in elements:
    print(ele.text)
'''
#3)element not available then return empty list
'''
elements= driver.find_elements(By.LINK_TEXT,"log in123")
print("elements returned:", len(elements)) #elements returned: 0
'''
#text vs get_attribute

driver.get("https://demo.nopcommerce.com/login?returnUrl=%2F")

# emailbox= driver.find_element(By.XPATH,"//input[@id='Email']")
# emailbox.clear()
# emailbox.send_keys("abc@gmail.com")
# time.sleep(2)


# print("result of text: ",emailbox.text) #empty
# print("result of get_attribute: ",emailbox.get_attribute("value")) #log in

# button=driver.find_element(By.XPATH,"//button[contains(@class,'button-1 login-button')]")
# time.sleep(3)
# print("result of text: ",button.text)
# print("result of get_attribute: ",button.get_attribute("value")) #empty
# print("result of get_attribute: ",button.get_attribute("innerText")) #Log in
# print("result of get_attribute: ",button.get_attribute("type"))  #submit

driver.quit()