from selenium import webdriver
from selenium.webdriver.common.by import By
import time



driver = webdriver.Chrome()
driver.get('https://demo.nopcommerce.com/')

driver.switch_to.new_window('window')

j = driver.find_element(By.XPATH,"//*[@class='ico-register']").get_attribute('href')
time.sleep(3)
driver.get(j)

time.sleep(10)
driver.close()