import requests
from selenium import webdriver
import time
from selenium.webdriver.common.by import By

# Launch browser
driver = webdriver.Chrome()
driver.maximize_window()
time.sleep(2)

driver.get("https://rustylinks.zomdir.com/")
time.sleep(2)

driver.find_element(By.LINK_TEXT, "Dead Link City").click()
time.sleep(2)

all_links = driver.find_elements(By.TAG_NAME, "a")

count = 0
for link in all_links:
    url = link.get_attribute("href")
    if url is None:   # skip empty hrefs
        continue
    try:
        res = requests.head(url, timeout=5)   # timeout avoids hanging
        if res.status_code >= 400:
            print(url, "is broken link")
            count += 1
        else:
            print(url, "is valid link")
    except requests.exceptions.RequestException as e:
        # Any connection error, DNS failure, timeout, etc.
        print(url, "is broken link (error:", e, ")")
        count += 1

print("Total broken links are:", count)

time.sleep(5)
driver.quit()