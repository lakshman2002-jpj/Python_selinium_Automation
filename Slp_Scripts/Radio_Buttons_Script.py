from selenium import webdriver
import time
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

time.sleep(3)
#driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.get("https://the-internet.herokuapp.com/checkboxes")
driver.maximize_window()
time.sleep(3)


#radio=driver.find_element(By.XPATH,"//*[@id='radio-btn-example']/fieldset/label[2]/input")

#radio.click()
'''
if radio.is_enabled() and not radio.is_selected():
    radio.click()

if radio.is_selected():
    radio.click()
time.sleep(2)

if radio.is_enabled():
    radio.click()

radios = driver.find_elements(By.NAME, "radioButton")

for r in radios:
    if r.get_attribute("value") == "radio2":
        r.click()
        break

radios = driver.find_elements(By.NAME, "radioButton")

# select all

for r in radios:
    if not r.is_selected():
        r.click()
    print("Selected: " + r.get_attribute("value"))

#deselect all

for r in radios:
    if r.is_selected():
        r.click()
    print("Deselected: " + r.get_attribute("value"))
'''
# is_selected radio button same as opposite work in is_enable and also is_displayed
'''
radio_checkbox1=driver.find_element(By.XPATH,"//*[@id='radio-btn-example']/fieldset/label[1]/input")

radio_checkbox2=driver.find_element(By.XPATH,"//*[@id='radio-btn-example']/fieldset/label[2]/input")

radio_checkbox3=driver.find_element(By.XPATH,"//*[@id='radio-btn-example']/fieldset/label[3]/input")


print("default selecting radio buttons: ")
print(radio_checkbox1.is_selected())
print(radio_checkbox2.is_selected())
print(radio_checkbox3.is_selected())

#aftre clicking radio_checkbox1
radio_checkbox1.click()
time.sleep(2)


print("afrer selecting radiobox1 buttons: ")
print(radio_checkbox1.is_selected())
print(radio_checkbox2.is_selected())
print(radio_checkbox3.is_selected())

#aftre clicking radio_checkbox2
radio_checkbox2.click()
time.sleep(2)

print("afrer selecting radiobox2 buttons: ")
print(radio_checkbox1.is_selected())
print(radio_checkbox2.is_selected())
print(radio_checkbox3.is_selected())

#aftre clicking radio_checkbox3
radio_checkbox3.click()
time.sleep(2)

print("afrer selecting radiobox3 buttons: ")
print(radio_checkbox1.is_selected())
print(radio_checkbox2.is_selected())
print(radio_checkbox3.is_selected())
'''

#example 2

radio_checkbox1=driver.find_element(By.XPATH,"//*[@id='checkboxes']/input[1]")

radio_checkbox2=driver.find_element(By.XPATH,"//*[@id='checkboxes']/input[2]")
print("default selecting radio buttons: ")
print(radio_checkbox1.is_selected()) #false
print(radio_checkbox2.is_selected()) #true
#click checkbox1

# radio_checkbox1.click()
# time.sleep(2)
# print("afte  selecting radiocheckbox1 buttons: ")
# print(radio_checkbox1.is_selected()) #true
# print(radio_checkbox2.is_selected()) #true

#click checkbox2
radio_checkbox2.click()
time.sleep(2)
print("afte  selecting radiocheckbox1 buttons: ")
print(radio_checkbox1.is_selected()) #false
print(radio_checkbox2.is_selected()) #false

time.sleep(2)





