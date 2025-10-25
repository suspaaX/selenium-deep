from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
import time

driver=webdriver.Chrome()
driver.get('https://www.dummyticket.com/dummy-ticket-for-visa-application/')
driver.maximize_window()

#birth selected


driver.find_element(By.XPATH,"//*[@id='dob']").click()

# dob_month = 'Aug'
# dob_year = '1993'
# dob_date = '10'

# dob_all_months=driver.find_element(By.XPATH,"//select[@class='ui-datepicker-month']//option").text

# dob_all_year=driver.find_element(By.XPATH,"//select[@class='ui-datepicker-year']//option").text


# try:
        
#     for month in dob_all_months:
#         if dob_month == month.text :
#             month.click()
#         # else:
#         #     driver.find_element(By.XPATH,"//*[@class='ui-icon ui-icon-circle-triangle-w']").click()

#     # for year in dob_all_year:
#     #     if dob_year==year.text:
#     #         year.click()
#     #     else:
#     #         driver.find_element(By.XPATH,"//*[@class='ui-icon ui-icon-circle-triangle-w']").click()
   
# except:
#     None



# all_dates=driver.find_elements(By.XPATH,"//table[@class='ui-datepicker-calendar']//tbody//td//a")

# try:

#     for date in all_dates:
#         if dob_date==date.text:
#             date.click()
#             break
# except:
#     None



# date = '16'
# month = 'Aug'
# year = '2026'

# driver.find_element(By.XPATH,"//input[@id='departon']").click()

# months= driver.find_elements(By.XPATH,"//select[@aria-label='Select month']//option")
# years = driver.find_elements(By.XPATH,"//select[@class='ui-datepicker-year']//option")

# try:
#     for elem in months:
#         if month == elem.text:
#             elem.click()

#     for ele in years:
#         if year == ele.text:
#             ele.click()

# except:
#     None
        

# all_dates = driver.find_elements(By.XPATH,"//table[@class='ui-datepicker-calendar']//tbody//tr/td//a")


# for elem in all_dates:
#     if date == elem.text:
#         elem.click()
#         break

dob_month = 'Jan'
dob_year = '1980'
dob_date = '25'



date_picker_month = Select(driver.find_element(By.XPATH,"//select[@aria-label='Select month']"))
date_picker_month.select_by_visible_text(dob_month)

date_picker_year= Select(driver.find_element(By.XPATH,"//select[@aria-label='Select year']"))
date_picker_year.select_by_visible_text(dob_year)
    


try:
    all_dates=driver.find_elements(By.XPATH,"//table[@class='ui-datepicker-calendar']//tbody//td//a")
    for date in all_dates:
        if dob_date==date.text:
            date.click()
            break
except:
    None


time.sleep(10)
driver.close()