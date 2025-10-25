from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver=webdriver.Chrome()
driver.get('https://admin-demo.nopcommerce.com/login?ReturnUrl=%2Fadmin%2F')

elem = driver.find_element(By.XPATH,"//input[@id='Email']")
print("value after get_attribute method applied:",elem.get_attribute('value'))
elem.clear()
elem.send_keys('abc@gmail.com')

'''#text(user page of webelement) VS get_attribute(inner text of webelement)'''

print("value after text method applied:",elem.text) #print noting

print("value after get_attribute method applied:",elem.get_attribute('value')) #print value of form


# button_text = driver.find_element(By.XPATH,"//*[text()='Log in']")

# print(button_text.text)#pring text
# print(button_text.get_attribute('type'))#print blank no value avaliable #inner text of webelement
# print(button_text.get_attribute('class'))

time.sleep(100)
driver.close()