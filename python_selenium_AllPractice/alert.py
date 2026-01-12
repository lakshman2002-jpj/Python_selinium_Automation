from selenium import webdriver
import time
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://the-internet.herokuapp.com/javascript_alerts")
time.sleep(2)

# jsAlert – accept
driver.find_element(By.XPATH, "//button[@onclick='jsAlert()']").click()
alert = driver.switch_to.alert
alert.accept()
time.sleep(2)
print("Alert accepted for jsAlert")
time.sleep(2)

# jsConfirm – dismiss
driver.find_element(By.XPATH, "//button[@onclick='jsConfirm()']").click()
alert = driver.switch_to.alert
alert.dismiss()
time.sleep(2)
print("Alert dismissed for jsConfirm")
# alert.accept()
# time.sleep(2)
# print("Alert accept for jsConfirm")
time.sleep(2)

# jsPrompt – enter text and accept
prompt_button = driver.find_element(By.XPATH, "//button[@onclick='jsPrompt()']")
prompt_button.click()
alert = driver.switch_to.alert
entered_text = "Hello Selenium"
alert.send_keys(entered_text)
alert.accept()
print("Prompt accepted with text for jsPrompt")
print("Prompt accepted; entered text: " + entered_text)
# alert.dismiss()
# print("Prompt dismiss with text for jsPrompt")
# time.sleep(2)
time.sleep(2)

driver.quit()


#example 2
'''

driver.get("https://mypage.rediff.com/login/dologin")

driver.find_element(By.XPATH,"//input[@id='btnLogin']").click()

time.sleep(2)

alertwindow=driver.switch_to.alert
print("alert text message:",alertwindow.text)  #alert text message: Please enter captcha

alertwindow=driver.switch_to.alert
time.sleep(4)
alertwindow.accept() # close alret window by clicking ok button
#alertwindow.dismiss() # close alert window by clicking cancel button
'''
#time.sleep(5)