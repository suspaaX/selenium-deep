from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver= webdriver.Chrome()
driver.get('https://opensource-demo.orangehrmlive.com/web/index.php/auth/login')
driver.maximize_window()
time.sleep(5)
orignal_window = driver.current_window_handle

driver.find_element(By.XPATH,"//a[text()='OrangeHRM, Inc']").click()

#confusion on close  they are close all window
all_window =driver.window_handles

for window in all_window:
    if window != orignal_window:
        driver.switch_to.window(window)
        print("now in new tab with url",driver.current_url)


driver.switch_to.window(orignal_window)


time.sleep(10)

# driver.close()
driver.quit()






