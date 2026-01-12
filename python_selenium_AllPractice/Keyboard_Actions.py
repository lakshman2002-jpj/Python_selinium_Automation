# ctrl + A
# ctrl + c
# Tab
# ctrl + v
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
driver =webdriver.Chrome()
driver.implicitly_wait(10)
driver.maximize_window()
time.sleep(2)
driver.get("https://text-compare.com/")
input1=driver.find_element(By.XPATH,"//textarea[@id='inputText1']")
input2=driver.find_element(By.XPATH,"//textarea[@id='inputText2']")

input1.send_keys("welcome to selenium")

act=ActionChains(driver)

#input ctrl+a select the text

# act.key_down(Keys.CONTROL)
# act.send_keys("a")
# act.key_up(Keys.CONTROL)
# act.perform()

act.key_down(Keys.CONTROL).send_keys("a").key_up(Keys.CONTROL).perform()
time.sleep(2)
# input ctrl+c copy the text

# act.key_down(Keys.CONTROL)
# act.send_keys("c")
# act.key_up(Keys.CONTROL)
# act.perform()

act.key_down(Keys.CONTROL).send_keys("c").key_up(Keys.CONTROL).perform()
time.sleep(2)
# press tab  key to  navigate to input2(second)

# act.send_keys(Keys.TAB)
# act.perform()
act.send_keys(Keys.TAB).perform()
time.sleep(2)
#input2 ctrl+v paste

# act.send_keys(Keys.CONTROL)
# act.send_keys("v")
# act.perform()

act.key_down(Keys.CONTROL).send_keys('v').key_up(Keys.CONTROL).perform()

time.sleep(2)
