from selenium import webdriver
import time
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

time.sleep(3)
driver.get("https://money.rediff.com/gainers/bes/daily/groupa")
driver.maximize_window()
time.sleep(2)
# self
# text_msg=driver.find_element(By.XPATH,"//a[contains(text(),'Tata Investment')]/self::a").text
# print(text_msg)

#parent
# text_msg=driver.find_element(By.XPATH,"//a[contains(text(),'Tata Investment')]/parent::td").text
# print(text_msg)

#child
# text_msg=driver.find_element(By.XPATH,"//a[contains(text(),'Tata Investment')]/ancestor::tr/child::td[1]").text
# print(text_msg)

# childs = driver.find_elements(By.XPATH,"//a[contains(text(),'Tata Investment')]/ancestor::tr/child::td")
# print(len(childs))

#ancestor
# text_msg=driver.find_element(By.XPATH,"//a[contains(text(),'Tata Investment')]/ancestor::tr").text
# print(text_msg) #Tata Investment A 708.40 742.05 + 4.75 Buy  |  Sell

#desendent
# text_msg=driver.find_element(By.XPATH,"//a[contains(text(),'Tata Investment')]/ancestor::tr/descendant::td[4]").text
# print(text_msg) #742.05

# text_msg=driver.find_element(By.XPATH,"//a[contains(text(),'Tata Investment')]/ancestor::tr/descendant::*").text
# print(text_msg) #Tata Investment

# desendents=driver.find_element(By.XPATH,"//a[contains(text(),'Tata Investment')]/ancestor::tr/descendant::*").text
# print(len(desendents)) #15

#following

# text_msg=driver.find_element(By.XPATH,"//a[contains(text(),'Tata Investment')]/ancestor::tr/following::*").text
# print(text_msg) #JSW Holdings A 20,217.45 20,944.00 + 3.59 Buy  |  Sell

# followings=driver.find_element(By.XPATH,"//a[contains(text(),'Tata Investment')]/ancestor::tr/following::*")
# print(len(followings)) #54

#following-sibling

# text_msg=driver.find_element(By.XPATH,"//a[contains(text(),'Tata Investment')]/ancestor::tr/following-sibling::*").text
# print(text_msg) #JSW Holdings A 20,217.45 20,885.00 + 3.30 Buy  |  Sell

# followings_siblings=driver.find_element(By.XPATH,"//a[contains(text(),'Tata Investment')]/ancestor::tr/following-sibling::*").text
# print(len(followings_siblings)) #54

#preceding

# text_msg=driver.find_element(By.XPATH,"//a[contains(text(),'Tata Investment')]/ancestor::tr/preceding::*").text
# print(text_msg) 

# precedings=driver.find_element(By.XPATH,"//a[contains(text(),'Tata Investment')]/ancestor::tr/preceding::*")
# print(len(precedings)) #0

#preceding-sibling
# text_msg=driver.find_element(By.XPATH,"//a[contains(text(),'Tata Investment')]/ancestor::tr/preceding-sibling::*").text
# print(text_msg) #Kesoram Industri A 6.52 7.82 + 19.94 Buy  |  Sell

# precedings_siblings=driver.find_element(By.XPATH,"//a[contains(text(),'Tata Investment')]/ancestor::tr/preceding-sibling::*").text
# print(len(precedings_siblings)) #49


driver.quit()