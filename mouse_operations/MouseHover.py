from selenium import webdriver
import time
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
driver.implicitly_wait(10)
time.sleep(5)

# ---- LOGIN ----
driver.find_element(By.NAME, "username").send_keys("Admin")
driver.find_element(By.NAME, "password").send_keys("admin123")
driver.find_element(By.XPATH, "//button[@type='submit']").click()

time.sleep(5)

# ---- MOUSE ACTIONS: Admin > User Management > Users ----
action = ActionChains(driver)

# Click ADMIN on left sidebar
admin = driver.find_element(By.XPATH, "//span[text()='Admin']")
admin.click()
time.sleep(3)

# Hover on User Management
user_mgm = driver.find_element(By.XPATH, "//span[text()='User Management ']")
action.move_to_element(user_mgm).perform()
time.sleep(2)
user_mgm.click()
time.sleep(2)
# Click Users
users = driver.find_element(By.PARTIAL_LINK_TEXT, "Users")
action.move_to_element(users).perform()

time.sleep(5)
driver.quit()


