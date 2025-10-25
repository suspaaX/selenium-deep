from selenium import webdriver
from selenium.webdriver.common.by import By
import os
import time

driver=webdriver.Chrome()
driver.implicitly_wait(10)
webpage = driver.get('https://www.primevideo.com/offers/nonprimehomepage/ref=dv_web_force_root')
driver.maximize_window()

driver.save_screenshot(os.getcwd()+ "//'home2.png")

time.sleep(10)
driver.close()  