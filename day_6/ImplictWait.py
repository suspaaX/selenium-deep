from selenium import webdriver
from selenium.webdriver.common.by import By
import time


driver = webdriver.Chrome()
driver.implicitly_wait(10)
driver.get('https://in.search.yahoo.com/')
driver.maximize_window()

searchbox=driver.find_element(By.XPATH,"//input[@class='sbq']")
searchbox.send_keys('selenium')
searchbox.submit()

driver.find_element(By.XPATH,"//a[@aria-label='Selenium']").click()

time.sleep(10)

driver.close()