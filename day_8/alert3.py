from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get('https://admin:admin@the-internet.herokuapp.com/basic_auth')
driver.maximize_window()





time.sleep(10)
driver.close()

#bypass without enter any kind of pop message injecet url with url with userid password fit in url