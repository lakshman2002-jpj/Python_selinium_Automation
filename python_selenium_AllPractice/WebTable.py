from selenium import webdriver
import time
from selenium.webdriver.common.by import By
driver =webdriver.Chrome()

driver.maximize_window()
time.sleep(2)


driver.get("https://testautomationpractice.blogspot.com/")
time.sleep(2)
#1)count number of rows & columns

numberofrows=len(driver.find_elements(By.XPATH,"//table[@name='BookTable']/tbody/tr"))
numberofcolumn=len(driver.find_elements(By.XPATH,"//table[@name='BookTable']/tbody/tr[1]/th"))
print("number of rows:",numberofrows) #7

print("number of colums:",numberofcolumn) #4


#2)read specific row & column data

data1=driver.find_element(By.XPATH,"//table[@name='BookTable']/tbody/tr[5]/td[1]").text
print(data1) #Master In Selenium

#3)read all the row & columns data

print("printing all the rows and colums data .............")
#using f stings

# for r in range(2, numberofrows+1):
#     for c in range(1, numberofcolumn+1):
#         data = driver.find_element(By.XPATH, f"//table[@name='BookTable']/tbody/tr[{r}]/td[{c}]").text
#         print(data, end='   ')
#     print()


# without using string formating
for r in range(2, numberofrows+1):
    for c in range(1, numberofcolumn+1):
        data = driver.find_element(By.XPATH, "//table[@name='BookTable']/tbody/tr[" + str(r) + "]/td[" + str(c) + "]").text
        print(data, end=' ')
    print()


#4) read data based on condition (list books name whose author is mukesh)

# for r in range(2, numberofrows + 1):
#     # build the XPath for the current row once
#     author_xpath = f"//table[@name='BookTable']/tbody/tr[{r}]/td[2]"
#     book_xpath   = f"//table[@name='BookTable']/tbody/tr[{r}]/td[1]"

#     author = driver.find_element(By.XPATH, author_xpath).text
#     if author.lower() == "mukesh":          # case‑insensitive match
#         book = driver.find_element(By.XPATH, book_xpath).text
#         print(f"{book}  {author}")

#with out using f strings

# for r in range(2, numberofrows + 1):
#     author_xpath = "//table[@name='BookTable']/tbody/tr[" + str(r) + "]/td[2]"
#     book_xpath   = "//table[@name='BookTable']/tbody/tr[" + str(r) + "]/td[1]"

#     author = driver.find_element(By.XPATH, author_xpath).text
#     if author.lower() == "mukesh":
#         book = driver.find_element(By.XPATH, book_xpath).text
#         print(book + "  " + author)