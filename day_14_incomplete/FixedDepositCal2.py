from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
import time

import sys 
sys.path.append('/Users/abhishekkumar/Desktop/selenium_deep/day_14_incomplete/XLUtils.py')
from XLUtils import readData,getRowCount

driver = webdriver.Chrome()
driver.get('https://www.calculator.net/simple-interest-calculator.html')
driver.find_element(By.XPATH,"//*[@class='clearbtn']").click()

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
    
    #code for filling the form

    driver.find_element(By.XPATH,"//*[@id='principal']").send_keys(principle1)
    driver.find_element(By.XPATH,"//*[@name='rate']").send_keys(roi)
    # ir_select = Select(driver.find_element(By.XPATH,"//*[@name ='ratebase']"))
    # ir_select.select_by_visible_text(frequency)
    driver.find_element(By.XPATH,"//*[@name='term']").send_keys(period_int)
    # term_select = Select(driver.find_element(By.XPATH,"//*[@name = 'ratebase']"))
    # term_select.select_by_visible_text(period_string)
    driver.find_element(By.XPATH,"//*[@type = 'image']").click()
    time.sleep(5)

    expected_value = driver.find_element(By.XPATH,"//table[@style='padding: 8px 0px;']/tbody/tr[1]/td[2]/b[2]")
    if expected_value.text == mat_value:
        print('test passed')



time.sleep(10)
driver.close()
