#--------mouse operation----------

#mouse hover // move_to_element()
#right click //context_click()
#double click //double_click()
#drag and drop //drag_and_drop(source and taget)

# slider drag_and_drop_by_offset(element,x,y)


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
import time

driver = webdriver.Chrome()
driver.get('https://www.railyatri.in/live-train-status')
driver.maximize_window()

obj1=driver.find_element(By.XPATH,"//a[@class='RY_vertical train_info_list train-info hide_action']")
obj2=driver.find_element(By.XPATH,"//a[normalize-space()='Time Table']")

act = ActionChains(driver)
act.move_to_element(obj1).move_to_element(obj2).click().perform()

driver.find_element(By.XPATH,"//input[@id='trainname']").send_keys('12394')

time.sleep(100)
driver.close()