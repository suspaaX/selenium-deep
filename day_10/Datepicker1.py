from selenium import webdriver 
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get('https://jqueryui.com/datepicker/')
driver.maximize_window()

# driver.switch_to.frame(0)
# driver.find_element(By.XPATH , "//*[@id='datepicker']").send_keys('22/07/2025')

year = '2020'
month = 'July'
day = '23'


while True:
    mon = driver.find_element(By.XPATH,"//span[@class='ui-datepicker-month']").text
    yr =driver.find_element(By.XPATH,"//span[@class='ui-datepicker-year']").text

    if mon == month and yr == year:
        break
    else:
        # driver.find_element(By.XPATH,"//span[text()='Next']").click()
        driver.find_element(By.XPATH,"//span[@class='ui-icon ui-icon-circle-triangle-w']").click()
        
all_date = driver.find_elements(By.XPATH,"//table[@class='ui-datepicker-calendar']//tbody/tr/td/a")



for elem in all_date:
    if  day == elem.text:
        elem.click()
        break

 
time.sleep(10)
driver.close()
