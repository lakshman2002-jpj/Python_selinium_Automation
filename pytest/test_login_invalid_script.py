import time
from selenium.webdriver.common.by import By

def test_hello():
    print("Hello World")

def test_login_invalid_case1(my_chrome_driver):
    username = "students"
    password = "Password123"

    my_chrome_driver.get("https://practicetestautomation.com/practice-test-login/")
    time.sleep(2)

    my_chrome_driver.find_element(By.ID, "username").send_keys(username)
    my_chrome_driver.find_element(By.ID, "password").send_keys(password)
    my_chrome_driver.find_element(By.ID,"submit").click()
    time.sleep(2)
    invalid=my_chrome_driver.find_element(By.XPATH,"//div[@id='error']")

    print(invalid.text)
    value= "Your username is invalid!"
    if invalid.text == value:
        print("yes its working:",value)
    else:
        print("its not working")

def test_login_invalid_case2(my_chrome_driver):
    username = "student"
    password = "Password"

    my_chrome_driver.get("https://practicetestautomation.com/practice-test-login/")
    time.sleep(2)

    my_chrome_driver.find_element(By.ID, "username").send_keys(username)
    my_chrome_driver.find_element(By.ID, "password").send_keys(password)
    my_chrome_driver.find_element(By.ID,"submit").click()
    time.sleep(2)
    invalid=my_chrome_driver.find_element(By.XPATH,"//div[@id='error']")

    print(invalid.text)
    value= "Your password is invalid!"
    if invalid.text == value:
        print("yes its working:",value)
    else:
        print("its not working")
