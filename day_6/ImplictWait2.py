from selenium import webdriver
from selenium.webdriver.common.by import By
import time


driver = webdriver.Chrome()
driver.implicitly_wait(10)
driver.get('https://www.google.com/')
driver.maximize_window()

searchbox=driver.find_element(By.XPATH,"//textarea[@class='gLFyf']")
searchbox.send_keys('selenium')
searchbox.submit()
# captca=driver.switch_to.alert
# captca.send_keys('accept')
# captca.accept()


time.sleep(10)

driver.find_element(By.XPATH,"//a[@aria-label='Selenium']").click()

driver.close()