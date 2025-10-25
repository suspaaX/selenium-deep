from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
import time

driver = webdriver.Chrome()
driver.get('https://www.w3schools.com/tags/tryit.asp?filename=tryhtml5_ev_ondblclick')
driver.maximize_window()

driver.switch_to.frame('iframeResult')

obj1 = driver.find_element(By.XPATH,"//button[text()='Double-click me']")

act = ActionChains(driver)
act.double_click(obj1).perform()


time.sleep(10)
driver.close()