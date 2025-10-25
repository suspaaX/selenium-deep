from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get('https://mail.rediff.com/cgi-bin/login.cgi')
driver.maximize_window()

driver.find_element(By.XPATH,"//*[@class='signin-btn']").click()
time.sleep(5)
log = driver.switch_to.alert
log.accept()

time.sleep(10)
driver.close()

