from selenium import webdriver
from selenium.webdriver.common.by import By
import time


driver = webdriver.Chrome()
driver.get('https://testautomationpractice.blogspot.com/')
driver.maximize_window()

#1)select single checkbox
# driver.find_element(By.XPATH,"//*[text()='Sunday']").click()

#2)select multiple checkbox


elems = driver.find_elements(By.XPATH,"//*[@class='form-check-input' and contains(@value,'day')]")

# print(len(elems))

#select all day
# for elem in elems:
#     elem.click()

# time.sleep(5)


#select checkboxes based on choice
# for elem in elems:
#     weekname=elem.get_attribute('id')
#     if (weekname == 'sunday' or weekname =='saturday'):
#         elem.click()


#select last three checkboxes

# for i in range(len(elems)-3,len(elems)):#-->4,7(5,6,7 elemts marked)
#     elems[i].click()


#selct first 2 checkbox

# for i in range(len(elems)):
#     if i<2:
#         elems[i].click()


#clear all checkbox

#select all day
for elem in elems:
    elem.click()

time.sleep(5)


for elem in elems:
    if elem.is_selected():
        elem.click()



time.sleep(10)
driver.close()