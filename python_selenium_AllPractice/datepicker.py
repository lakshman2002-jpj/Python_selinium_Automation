from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://jqueryui.com/datepicker/")

driver.switch_to.frame(0)

#driver.find_element(By.XPATH,"//*[@id='datepicker']").send_keys("18/12/2025") #dd/mm/yyyy

year, month, day = "2026", "December", "18"

driver.find_element(By.ID, "datepicker").click()

while True:
    cur_month = driver.find_element(By.XPATH, "//span[@class='ui-datepicker-month']").text
    cur_year = driver.find_element(By.XPATH, "//span[@class='ui-datepicker-year']").text
    if cur_month == month and cur_year == year:
        break
    driver.find_element(By.XPATH, "//a[@data-handler='next']").click()

dates = driver.find_elements(By.XPATH, "//table[@class='ui-datepicker-calendar']/tbody/tr/td/a")



for ele in dates:
    if ele.text==day:
        ele.click()
        break


print(day,month,year) #18 December 2026

time.sleep(2)
driver.quit()
