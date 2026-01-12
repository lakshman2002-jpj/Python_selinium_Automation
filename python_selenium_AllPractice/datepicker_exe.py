
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.dummyticket.com/")

# 1️  Click “Buy Ticket”
driver.find_element(By.XPATH, "//a[contains(text(),'Buy Ticket')]").click()
time.sleep(2)

# 2️  Open the date‑picker
driver.find_element(By.ID, "dob").click()
time.sleep(2)

# 3️ Select month (Dec)
month_sel = Select(driver.find_element(By.XPATH, "//select[@class='ui-datepicker-month']"))
month_sel.select_by_visible_text("Dec")
time.sleep(2)

# 4️  Select year (2024)
year_sel = Select(driver.find_element(By.XPATH, "//select[@class='ui-datepicker-year']"))
year_sel.select_by_visible_text("2024")
time.sleep(2)

# 5️  Pick the day (25)
day=driver.find_element(By.XPATH, "//a[text()='25']").click()
time.sleep(2)

# 6️ Print the full selected date
selected_date = driver.find_element(By.ID, "dob").get_attribute("value")
print("Selected date:", selected_date)
   
driver.quit()