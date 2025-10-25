from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get('https://mypage.rediff.com/login/dologin')
driver.maximize_window()

driver.find_element(By.XPATH,"//*[@class='submitbtn']").click()
time.sleep(5)
pop_up=driver.switch_to.alert.accept()


time.sleep(5)
driver.close