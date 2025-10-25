from selenium import webdriver
from selenium.webdriver.common.by import By # type: ignore
from selenium.webdriver import ActionChains,Keys
import time

driver = webdriver.Chrome()
driver.get('https://text-compare.com/')
driver.maximize_window()

input1 = driver.find_element(By.XPATH,"//*[@name ='text1']").send_keys("welcome to testing demo...")
input2 = driver.find_element(By.XPATH,"//*[@name ='text2']")
act = ActionChains(driver)

# cntrl+a
act.key_down(Keys.CONTROL)
act.send_keys('a')
act.key_up(Keys.CONTROL)
act.perform()

# # cntrl+c

act.key_down(Keys.CONTROL)
act.send_keys("c")
act.key_up(Keys.CONTROL)
act.perform()


# cntrl+v

act.key_down(Keys.CONTROL)
act.send_keys("v")
act.key_up(Keys.CONTROL)
act.perform()

#tab

# act.send_keys('tab')
# act.perform()
# time.sleep(5)

time.sleep(10)
driver.close()