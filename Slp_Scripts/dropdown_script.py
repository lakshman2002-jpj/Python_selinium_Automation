from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
driver = webdriver.Chrome()

time.sleep(3)
#driver.get('https://rahulshettyacademy.com/AutomationPractice/')

#time.sleep(3)

# element = driver.find_element(By.ID,"dropdown-class-example")
# select_value = Select(element)


'''
select_value.select_by_index(1)
#select_value.select_by_value("option3")
#select_value.select_by_visible_text("Option2")
time.sleep(3)

select_value.deselect_by_index(0)    #it will help you only when user selected multiple options from dropdown
time.sleep(3)


# driver.find_element(By.ID,"autocomplete").send_keys("ind")
# time.sleep(2)

'''
'''
#using index 

select_value.select_by_index(1)
print("Selected:", select_value.first_selected_option.text)
time.sleep(2)
if select_value.is_multiple:
    select_value.deselect_by_index(1)
    
print("Deselected:",select_value.first_selected_option.text)
time.sleep(2)

#using value

select_value.select_by_value("option3")
print("Selected:", select_value.first_selected_option.text)
time.sleep(2)
if select_value.is_multiple:
    select_value.deselect_by_value("option3")
    
print("Deselected:",select_value.first_selected_option.text)

time.sleep(2)

#using visible-text

select_value.select_by_visible_text("Option2")
print("Selected:", select_value.first_selected_option.text)

if select_value.is_multiple:
    select_value.deselect_by_visible_text("Option2")
    
print("Deselected:",select_value.first_selected_option.text)

time.sleep(2)

'''
#value=driver.find_element(By.ID,"autocomplete").send_keys("am")

#time.sleep(2)

# suggestions = driver.find_element(By.XPATH,"//li[@class='ui-menu-item'][2]")
# if suggestions.text == "India":
   
#    suggestions.click()


# suggestion_elements = driver.find_elements(By.XPATH, "//li[@class='ui-menu-item']")

# for suggestion in suggestion_elements:
#     print("Suggestion: " + suggestion.text)

# # click the one that equals 
# for suggestion in suggestion_elements:
#     if suggestion.text == "am":
#         suggestion.click()
#         break



#example

driver.get("https://the-internet.herokuapp.com/")
time.sleep(2)
driver.find_element(By.LINK_TEXT,"Dropdown").click()
element = driver.find_element(By.ID,"dropdown")

select_value = Select(element)
time.sleep(2)

#using index 

select_value.select_by_index(0)
print("Selected:", select_value.first_selected_option.text)
time.sleep(2)
if select_value.is_multiple:
    select_value.deselect_by_index(0)
    
print("Deselected:",select_value.first_selected_option.text)
time.sleep(2)

#using value

select_value.select_by_value("1")
print("Selected:", select_value.first_selected_option.text)
time.sleep(2)
if select_value.is_multiple:
    select_value.deselect_by_value("1")
    
print("Deselected:",select_value.first_selected_option.text)
time.sleep(2)

#using visible-text

select_value.select_by_visible_text("Option 2")
print("Selected:", select_value.first_selected_option.text)

if select_value.is_multiple:
    select_value.deselect_by_visible_text("Option 2")
    
print("Deselected:",select_value.first_selected_option.text)


time.sleep(2)

driver.quit()
