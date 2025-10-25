from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time


driver=webdriver.Chrome()
driver.get("https://admin-demo.nopcommerce.com/login?ReturnUrl=%2Fadmin%2F")
time.sleep(2)

elem= driver.find_element(By.ID ,"Email")
elem.clear()
elem.send_keys("admin@yourstore.com")
elem= driver.find_element(By.ID,"Password")
elem.clear()
elem.send_keys("admin")
elem.find_element(By.XPATH,"/html/body/div[6]/div/div/div/div/div[2]/div[1]/div/form/div[3]/button").click()

time.sleep(100)
driver.close()

