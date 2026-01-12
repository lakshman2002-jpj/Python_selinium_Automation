
from selenium import webdriver
import time
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

time.sleep(3)
driver.get("https://www.saucedemo.com/")

time.sleep(2)
'''
#my_text = driver.find_element(By.CLASS_NAME,"login_logo")

#using xpath
#my_text = driver.find_element(By.XPATH,"//div[@class='login_container']")

#using css selector name 
#my_text = driver.find_element(By.CSS_SELECTOR,".login_logo")

#using css selector tag and class
#my_text = driver.find_element(By.CSS_SELECTOR,"div.login_logo")


#using xpath with id
#my_text = driver.find_element(By.XPATH,"//div[@id='login_credentials']")

#using xpath with class
#my_text = driver.find_element(By.XPATH,"//div[@class='login_credentials']")

#Use * on place of attribute name 
#my_text = driver.find_element(By.XPATH,"//div[@*='login_credentials']")

time.sleep(2)
print(my_text.text)

#assert my_text.text == "Swag labs", "Name Mismatch"
'''


username = "standard_user"
password = "secret_sauce"
#username send keys
#using id,name,class_name,tag_name
'''
driver.find_element(By.ID,"user-name").send_keys(username)

driver.find_element(By.NAME,"user-name").send_keys(username)

driver.find_element(By.CLASS_NAME,"input_error.form_input").send_keys(username)

driver.find_element(By.TAG_NAME,"input").send_keys(username)
'''
#using css selector
'''
driver.find_element(By.CSS_SELECTOR,"#user-name").send_keys(username)
driver.find_element(By.CSS_SELECTOR,"input#user-name").send_keys(username)

driver.find_element(By.CSS_SELECTOR,".input_error.form_input").send_keys(username)
driver.find_element(By.CSS_SELECTOR,"input.input_error.form_input").send_keys(username)

driver.find_element(By.CSS_SELECTOR,"[data-test='username']").send_keys(username)
driver.find_element(By.CSS_SELECTOR,"input[data-test='username']").send_keys(username)

driver.find_element(By.CSS_SELECTOR,"#user-name[name='user-name']").send_keys(username)
driver.find_element(By.CSS_SELECTOR,"input#user-name[name='user-name']").send_keys(username)

driver.find_element(By.CSS_SELECTOR,".input_error.form_input[data-test='username']").send_keys(username)
driver.find_element(By.CSS_SELECTOR,"input.input_error.form_input[data-test='username']").send_keys(username)
'''
#using xpath
'''
driver.find_element(By.XPATH,"//input[@id='user-name']").send_keys(username)
driver.find_element(By.XPATH,"//input[@name='user-name']").send_keys(username)
driver.find_element(By.XPATH,"//input[@class='input_error form_input']").send_keys(username)
driver.find_element(By.XPATH,"//input[@*='user-name']").send_keys(username)

driver.find_element(By.XPATH,"//input[@name='user-name' or @placeholder='Username']").send_keys(username)
driver.find_element(By.XPATH,"//input[@id='user-name' and @placeholder='Username']").send_keys(username)
driver.find_element(By.XPATH,"//input[contains(@class,'input_error')]").send_keys(username)
'''

time.sleep(1)

#password send keys
'''
#using id,name,class_name,tag_name

driver.find_element(By.ID,"password").send_keys(password)
driver.find_element(By.NAME,"password").send_keys(password)
driver.find_element(By.CLASS_NAME,"input_error.form_input").send_keys(password)
driver.find_element(By.TAG_NAME,"input").send_keys(password)
'''
#using css selector
'''
driver.find_element(By.CSS_SELECTOR,"#password").send_keys(password)
driver.find_element(By.CSS_SELECTOR,"input#password").send_keys(password)
driver.find_element(By.CSS_SELECTOR,".input_error.form_input").send_keys(password)
driver.find_element(By.CSS_SELECTOR,"input.input_error.form_input").send_keys(password)
driver.find_element(By.CSS_SELECTOR,"[data-test='password']").send_keys(password)
driver.find_element(By.CSS_SELECTOR,"input[data-test='password']").send_keys(password)
driver.find_element(By.CSS_SELECTOR,"#password[name='password']").send_keys(password)
driver.find_element(By.CSS_SELECTOR,"input#password[name='password']").send_keys(password)
driver.find_element(By.CSS_SELECTOR,".input_error.form_input[data-test='password']").send_keys(password)
driver.find_element(By.CSS_SELECTOR,"input.input_error.form_input[data-test='password']").send_keys(password)
'''
#using xpath
'''
driver.find_element(By.XPATH,"//input[@id='password']").send_keys(password)
driver.find_element(By.XPATH,"//input[@name='password']").send_keys(password)
driver.find_element(By.XPATH,"//input[@class='input_error form_input']").send_keys(password)
driver.find_element(By.XPATH,"//input[@*='password']").send_keys(password)
driver.find_element(By.XPATH,"//input[@name='password' or @placeholder='Password']").send_keys(password)
driver.find_element(By.XPATH,"//input[@id='password' and @placeholder='Password']").send_keys(password)
driver.find_element(By.XPATH,"//input[contains(@class,'input_error')]").send_keys(password)
'''


time.sleep(5)
#click on login button
'''
#id,name,class_name,tag_name
driver.find_element(By.ID,"login-button").click()
driver.find_element(By.NAME,"login-button").click()
driver.find_element(By.CLASS_NAME,"login-button").click()
driver.find_element(By.TAG_NAME,"input").click()

#using css selector

driver.find_element(By.CSS_SELECTOR,"#login-button").click()
driver.find_element(By.CSS_SELECTOR,"input#login-button").click()
driver.find_element(By.CSS_SELECTOR,".btn_action").click()
driver.find_element(By.CSS_SELECTOR,"input.btn_action").click()
driver.find_element(By.CSS_SELECTOR,"[data-test='login-button']").click()
driver.find_element(By.CSS_SELECTOR,"input[data-test='login-button']").click()
driver.find_element(By.CSS_SELECTOR,"#login-button.btn_action").click()
driver.find_element(By.CSS_SELECTOR,"input#login-button.btn_action").click()

#using xpath

driver.find_element(By.XPATH,"//input[@id='login-button']").click()
driver.find_element(By.XPATH,"//input[@name='login-button']").click()
driver.find_element(By.XPATH,"//input[@class='btn_action']").click()
driver.find_element(By.XPATH,"//input[@*='login-button']").click()
driver.find_element(By.XPATH,"//input[@name='login-button' or @value='Login']").click()
driver.find_element(By.XPATH,"//input[@id='login-button' and @value='login']").click()
driver.find_element(By.XPATH,"//input[contains(@class,'btn_action')]").click()
'''

'''
#css selector using 
my_text = driver.find_element(By.CLASS_NAME,"app_logo")
my_text = driver.find_element(By.CSS_SELECTOR,".app_logo")
my_text = driver.find_element(By.CSS_SELECTOR,"div.app_logo")


#xpath using 
my_text = driver.find_element(By.XPATH,"//div[@class='app_logo']")
my_text = driver.find_element(By.XPATH,"//div[@id='header_container']")
my_text = driver.find_element(By.XPATH,"//div[@*='header_container']")


print(my_text.text)
'''


time.sleep(5)
driver.quit()
