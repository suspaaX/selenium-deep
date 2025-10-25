from selenium import webdriver
from selenium.webdriver.common.by import By
import time


driver_option=webdriver.ChromeOptions()
driver_option.add_argument('--disable-notifications')
driver=webdriver.Chrome(driver_option)
driver.maximize_window()
driver.get('https://www.gps-coordinates.net/my-location')


time.sleep(10)
driver.close()

