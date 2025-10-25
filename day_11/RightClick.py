from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
import time

driver = webdriver.Chrome()
driver.get('https://swisnl.github.io/jQuery-contextMenu/demo.html')
driver.maximize_window()

obj1 = driver.find_element(By.XPATH,"//span[text()='right click me']")
act = ActionChains(driver)

act.context_click(obj1).perform()

time.sleep(10)
driver.close()