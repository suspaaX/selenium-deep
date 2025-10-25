from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver=webdriver.Chrome()
driver.get("https://www.facebook.com/")
driver.maximize_window()
time.sleep(5)

'''#tag and id'''
# driver.find_element(By.CSS_SELECTOR,"input#email").send_keys("admin")

'''#tag and name'''
# driver.find_element(By.CSS_SELECTOR,"input#pass").send_keys("admin123")
'''
# tage and attribute'''
# driver.find_element(By.CSS_SELECTOR,"button[data-testid=royal-login-button]").click()
# driver.find_element(By.CSS_SELECTOR,"a[data-testid=open-registration-form-button]").click()

'''#tag and class 
'''
# driver.find_element(By.CSS_SELECTOR,"a._42ft").click()

#remove spaces from class name

#tag class and attribute

# driver.find_element(By.CSS_SELECTOR,"input.inputtext[data-testid=royal-pass]").send_keys("admin")


time.sleep(15)
driver.close() 