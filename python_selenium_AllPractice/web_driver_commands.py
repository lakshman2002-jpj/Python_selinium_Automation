from selenium import webdriver
import time
from selenium.webdriver.common.by import By
driver =webdriver.Chrome()

#driver.get("https://www.saucedemo.com/")
driver.maximize_window()
time.sleep(2)

#application commands
'''
print("Page title is: ",driver.title)
print(driver.current_url)
print(driver.page_source)
'''
#conditional commands

#is_displayed and #is_enabled
'''
driver.get("https://demo.nopcommerce.com/")
time.sleep(2)
searchbox=driver.find_element(By.XPATH,"//input[@id='small-searchterms']")
print("search box displayed: ",searchbox.is_displayed())
time.sleep(2)
print("search box enabled: ",searchbox.is_enabled())

'''
#is_selected for radio button,checkbox

driver.get("https://demo.nopcommerce.com/register?returnUrl=%2F")
time.sleep(2)
radio_male=driver.find_element(By.XPATH,"//input[@id='gender-male']")
radio_female=driver.find_element(By.XPATH,"//input[@id='gender-female']")

print("default selecting radio buttons: ")
print(radio_male.is_selected())
print(radio_female.is_selected())

radio_male.click()
print("after selecting male radio button: ")
print(radio_male.is_selected())
print(radio_female.is_selected())

radio_female.click()
print("after selecting female radio button: ")
print(radio_male.is_selected())
print(radio_female.is_selected())

#browser commands

#driver.close()
#driver.quit()

#navigation commands

#back(),forward(),refresh()
'''
driver.get("https://www.saucedemo.com/")
time.sleep(2)
driver.get("https://www.facebook.com/")
time.sleep(2)
driver.back()
time.sleep(2)
driver.forward()
time.sleep(2)
driver.refresh()
time.sleep(2)

'''

#waiting commands
#implicit wait
'''
driver.implicitly_wait(10)
driver.get("http://www.google.com/")

searchbox=driver.find_element(By.NAME,"q")

searchbox.send_keys("selenium")

searchbox.submit()
driver.implicitly_wait(10)
driver.find_element(By.XPATH,"//h3[text()='selenium']").click()

driver.quit()
'''
'''
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.implicitly_wait(10)


driver.get("http://www.google.com/")

# Search for Selenium
searchbox = driver.find_element(By.NAME, "q")
searchbox.send_keys("selenium")
searchbox.submit()

# Wait for search results and click the first one
try:
    element = WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable((By.XPATH, "(//h3)[1]"))
    )
    driver.execute_script("arguments[0].click();", element)  # safer JS click
    print("Clicked on first search result successfully!")
except Exception as e:
    print("Element not found or not clickable:", e)
EC.element_to_be_clickable((By.XPATH, "//h3[contains(.,'Selenium')]"))
driver.quit()
'''