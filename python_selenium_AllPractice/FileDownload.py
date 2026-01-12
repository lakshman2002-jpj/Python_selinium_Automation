# import time
# from selenium import webdriver
# from selenium.webdriver.common.by import By

# def chrome_set_up():
#     driver = webdriver.Chrome()
#     return driver

# driver = chrome_set_up()
# driver.maximize_window()

# # A reliable page that hosts a direct PDF download link
# driver.get("https://www.thinkbroadband.com/download.html")
# time.sleep(2)                     # let the page load

# # Find the “Download” button for the PDF and click it
# download_btn = driver.find_element(By.XPATH, "//a[contains(@href, '.pdf') and contains(text(),'Download')]")
# download_btn.click()

# # Keep the browser open a few seconds so the download starts
# time.sleep(5)

# driver.quit()

# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.edge.service import Service
# import time

# def edge_setup():
#     service = Service("msedgedriver.exe")
#     return webdriver.Edge(service=service)

# driver = edge_setup()
# driver.get("https://file-examples.com/index.php/text-files-and-archives-download/")
# driver.maximize_window()
# time.sleep(2)
# driver.find_element(By.XPATH,"//*[@id='table-files']/tbody/tr[2]/td[5]/a").click()



from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time

# -------------------------------------------------
# 1️⃣ Download a PDF
# -------------------------------------------------
def download_pdf():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)

    driver.maximize_window()
    driver.get("https://file-examples.com/index.php/sample-documents-download/sample-pdf-download/")
    time.sleep(2)  # let the page load

    # click the “Download sample PDF” link
    driver.find_element(By.XPATH, "//a[contains(text(),'Download sample PDF')]").click()
    time.sleep(5)  # give the download a moment to start

    driver.quit()

# -------------------------------------------------
# 2️⃣ Upload a file
# -------------------------------------------------
def upload_file():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)

    driver.maximize_window()
    driver.get("https://the-internet.herokuapp.com/upload")
    time.sleep(2)

    # replace the path below with a file that actually exists on your machine
    file_path = r"C:\Users\YourUser\Downloads\sample.pdf"
    driver.find_element(By.ID, "file-upload").send_keys(file_path)

    driver.find_element(By.ID, "file-submit").click()
    time.sleep(3)  # optional – see the result

    driver.quit()


