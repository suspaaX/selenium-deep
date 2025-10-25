from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get('https://www.selenium.dev/selenium/docs/api/java/index.html')
driver.maximize_window()

driver.find_element(By.XPATH,"//*[text()='org.openqa.selenium']").click()
time.sleep(5)
driver.find_element(By.XPATH,"//*[text()='WebDriver']").click()
time.sleep(5)
driver.find_element(By.XPATH,"//*[@class='nav-bar-cell1-rev']").click()
time.sleep(5)


time.sleep(10)
driver.close()