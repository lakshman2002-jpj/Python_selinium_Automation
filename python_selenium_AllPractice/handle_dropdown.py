from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome()
driver.maximize_window()
time.sleep(2)

driver.get("https://testautomationpractice.blogspot.com/")     
time.sleep(2)

# locate the <select> element
country_select_element = driver.find_element(By.ID, "country")

# wrap it with Select
country_dropdown = Select(country_select_element)

# choose “India” by visible text
# country_dropdown.select_by_visible_text("India")
# time.sleep(2)

# (add any further actions you need here)



# country_dropdown.select_by_value("germany") 
# time.sleep(2)

# country_dropdown.select_by_index(5)
# time.sleep(2)

#capture alla the options and print them

all_options = country_dropdown.options
print("Total options in dropdown:", len(all_options))
# time.sleep(2) #Total options in dropdown: 10

# for option in all_options:
#     print(option.text)

#select option from dropdown without using built-in mwthods

# for option in all_options:
   
#    if option.text == "India":
#        option.click()
#        break    

# all_options =driver.find_elements(By.XPATH,"//select[@id='country']/option")
# print("total options:",len(all_options))  #total options: 10

time.sleep(5)

driver.quit()