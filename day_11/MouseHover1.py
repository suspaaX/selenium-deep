from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
import time

driver = webdriver.Chrome()
driver.get('https://www.snapdeal.com/')
driver.maximize_window()

obj1 = driver.find_element(By.XPATH,"//li[1]//a[1]//span[2]")
obj2 = driver.find_element(By.XPATH,"//span[normalize-space()='Formal Shoes']")

act = ActionChains(driver)
act.move_to_element(obj1).move_to_element(obj2).click().perform()



time.sleep(10)
driver.close()