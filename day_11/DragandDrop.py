from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
import time

driver=webdriver.Chrome()
driver.implicitly_wait(10)

driver.get('https://testautomationpractice.blogspot.com/')
driver.maximize_window()

source = driver.find_element(By.XPATH,"//div[@id='draggable']")
target = driver.find_element(By.XPATH,"//div[@id='droppable']")

act = ActionChains(driver)
act.drag_and_drop(source,target).perform()

time.sleep(10)
driver.close()

