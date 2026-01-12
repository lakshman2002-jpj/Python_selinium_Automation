'''
from selenium import webdriver
import time
from selenium.webdriver.common.by import By
driver =webdriver.Chrome()

driver.maximize_window()
time.sleep(2)


driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

#only parent window id
# windowid=driver.current_window_handle
# print("parent window id:",windowid)


time.sleep(2)
#click on orangeHRM link in footer
#approch1
driver.find_element(By.LINK_TEXT,"OrangeHRM, Inc").click()
time.sleep(2)
windowsID = driver.window_handles

parentwindowID = windowsID[0]
childwindowID = windowsID[1]

driver.switch_to.window(childwindowID)
print("child window title:",driver.title)

driver.switch_to.window(parentwindowID)
print("parent window title:",driver.title)



driver.quit()
'''

# Alternative approach using WebDriverWait
'''
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

main = driver.current_window_handle
print("Main window id:", main)

wait = WebDriverWait(driver,5)
footer = wait.until(EC.element_to_be_clickable((By.PARTIAL_LINK_TEXT,"OrangeHRM")))
footer.click()

driver.switch_to.window(driver.window_handles[-1])
print("Second page title:", driver.title)

driver.switch_to.window(main)
print("Back to main page title:", driver.title)


'''
