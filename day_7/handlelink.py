from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver=webdriver.Chrome()
driver.get('https://demo.nopcommerce.com/')
driver.maximize_window()



#click an link
# link = driver.find_element(By.LINK_TEXT,"Digital downloads").click()
# link2 = driver.find_element(By.PARTIAL_LINK_TEXT,"Appa").click()

#find total no link in webpage


total_link = driver.find_elements(By.XPATH,"//a")
# total_link = driver.find_elements(By.TAG_NAME,"a")


for i in total_link:
    print(i.text)

# print(len(total_link))

time.sleep(10)
driver.quit()













# link 
# #internal linl
# #external link
# #broken link