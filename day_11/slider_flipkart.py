from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
import time

driver=webdriver.Chrome()
driver.implicitly_wait(10)

driver.get('https://www.flipkart.com/mobile-phones-store')
driver.maximize_window()

min_slider = driver.find_element(By.XPATH,"//div[@class='iToJ4v Kaqq1s']//div[@class='PYKUdo']")
# max_slider = driver.find_element(By.XPATH,"//div[@class='iToJ4v D0puJn']//div[@class='PYKUdo']")


print('default value')
print(min_slider.location) 


act = ActionChains(driver)
act.drag_and_drop_by_offset(min_slider,120,0).perform()

print('default value')
print(min_slider.location) 

time.sleep(10)
driver.close()