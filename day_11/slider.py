from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
import time

driver=webdriver.Chrome()
driver.implicitly_wait(10)

driver.get('https://www.jqueryscript.net/demo/Price-Range-Slider-jQuery-UI/')
driver.maximize_window()

min_slider = driver.find_element(By.XPATH,"//div[@id='slider-range']//span[1]")
max_slider = driver.find_element(By.XPATH,"//div[@id='slider-range']//span[2]")


print('default value')
print(min_slider.location)  #{'x': 59, 'y': 257}
print(max_slider.location)  #{'x': 767, 'y': 257}


act = ActionChains(driver)
act.drag_and_drop_by_offset(min_slider,100,0).perform()
act.drag_and_drop_by_offset(max_slider,-40,0).perform()

print('after performing action')
print(min_slider.location) #{'x': 158, 'y': 257}
print(max_slider.location) #{'x': 725, 'y': 257}

time.sleep(10)
driver.close()