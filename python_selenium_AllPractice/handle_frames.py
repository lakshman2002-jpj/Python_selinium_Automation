from selenium import webdriver
import time
from selenium.webdriver.common.by import By
driver =webdriver.Chrome()

driver.maximize_window()
time.sleep(2)
driver.get("https://www.selenium.dev/selenium/docs/api/java/index.html?overview-summary.html")


driver.find_element(By.LINK_TEXT,"org.openqa.selenium.bidi").click()

time.sleep(2)

driver.find_element(By.PARTIAL_LINK_TEXT,"WebDriver").click()


driver.find_element(By.XPATH,"//*[@id='navbar-top-firstrow']/li[8]/a").click()
time.sleep(5)
