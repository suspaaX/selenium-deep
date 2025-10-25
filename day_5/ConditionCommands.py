from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver=webdriver.Chrome()
driver.get('https://demo.nopcommerce.com/register?returnUrl=%2F')
driver.maximize_window()


# test1 = driver.find_element(By.XPATH,"//input[@id='small-searchterms']")

# test1.is_selected()
# print(test1.is_displayed())
# print(test1.is_enabled())

test_male =  driver.find_element(By.XPATH,"//label[normalize-space()='Male']")

test_female =  driver.find_element(By.XPATH,"//label[normalize-space()='Female']")
time.sleep(3)

# print("Not selecting any button....")
# print(f"default status is test_male:",test_male.is_selected())
# print(f"default status is test_female:",test_female.is_selected())

# select male button 
test_male.click()

# print("selecting male button....")
# print(test_male.is_selected())
# print(test_female.is_selected())


#select female button 

test_female.click()
# print(test_male.is_selected())
# print(test_female.is_selected())



time.sleep(10)
driver.close()




'''giving error after click still showing both false'''