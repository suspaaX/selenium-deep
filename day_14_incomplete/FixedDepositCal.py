from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
import time

import sys 
sys.path.append('/Users/abhishekkumar/Desktop/selenium_deep/day_14/XLUtils.py')
from XLUtils import readData,getRowCount

driver = webdriver.Chrome()
#driver.get('https://groww.in/calculators/fd-calculator')
#driver.get('https://www.moneycontrol.com/fixed-income/calculator/state-bank-of-india-sbi/fixed-deposit-calculator-SBI-BSB001.html')
driver.get('https://cleartax.in/s/simple-compound-interest-calculator')
driver.maximize_window()

# file --> workbook --> sheet --> rows --> cells

file = '/Users/abhishekkumar/Desktop/selenium_deep/day_14/excel_files/CalDataDemo.xlsx'
rows = getRowCount(file,'Sheet1')

for r in range(2,rows+1): 

    principle1 = readData(file,'Sheet1',r,1)
    roi = readData(file,'Sheet1',r,2 )
    period_int = readData(file,'Sheet1',r,3) 
    period_string = readData(file,'Sheet1',r,4) 
    frequency = readData(file,'Sheet1',r,5) 
    mat_value = readData(file,'Sheet1',r,6) 

    #code for clear value
    driver.find_element(By.XPATH,"//*[@id='TOTAL_INVESTMENT']").clear()
    driver.find_element(By.XPATH,"//*[@id='RATE_OF_INTEREST']").clear()
    driver.find_element(By.XPATH,"//*[@id='FD_TIME_IN_YEARS']").clear()
    time.sleep(2)

    #code for filling the form

    # driver.find_element(By.XPATH,"//*[@id='TOTAL_INVESTMENT']").send_keys(principle1)
    # time.sleep(1)
    # driver.find_element(By.XPATH,"//*[@id='RATE_OF_INTEREST']").send_keys(roi)
    # time.sleep(1)
    driver.find_element(By.XPATH,"//*[@id='FD_TIME_IN_YEARS']").send_keys(period_int)
    time.sleep(1)
    # select_ymd = driver.find_elements(By.XPATH,"//*[@class='contentAccent cur-po']")

    # for ymd in select_ymd:
    #     if ymd.text == period_string:
    #         ymd.click()

    # expected_value = driver.find_element(By.XPATH,"//table[@class='tb10Table borderPrimary']/tr[3]/td[2]")
    # if expected_value.text == mat_value:
    #     print('test passed')


time.sleep(10)
driver.close()
