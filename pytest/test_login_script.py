import time
from selenium.webdriver.common.by import By

def test_hello():
    print("Hello World")

def test_login_with_valid(my_chrome_driver):
    username = "student"
    password = "Password123"

    my_chrome_driver.get("https://practicetestautomation.com/practice-test-login/")
    time.sleep(2)

    my_chrome_driver.find_element(By.ID, "username").send_keys(username)
    my_chrome_driver.find_element(By.ID, "password").send_keys(password)
    my_chrome_driver.find_element(By.ID,"submit").click()
    time.sleep(2)
    home_value = "Logged In Successfully"
    home_page_value = my_chrome_driver.find_element(By.XPATH,"//h1[@class='post-title']")
    #print(home_page_value.text)
    if home_page_value.text == home_value:
        print("logged in successfully")
    else:
        print("message incorrect")



