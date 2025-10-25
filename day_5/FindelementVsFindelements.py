from selenium import webdriver
from selenium.webdriver.common.by import By
import time


driver = webdriver.Chrome()
driver.get('https://demo.nopcommerce.com/')
driver.maximize_window()

'''#1)locating matching with single elements'''

# elem=driver.find_element(By.XPATH,"//input[@id='small-searchterms']")
# elem.send_keys('mac-book air m1 chip')

'''#2)locating matching with multiple webelements'''

# elem = driver.find_element(By.XPATH,"//*[@class='footer']//a")
# print(elem.text) #Sitemap
# print(len(elem))

'''#3)element no available then no such element excetion'''

# elem = driver.find_element(By.LINK_TEXT,"Log in").click()

# elem = driver.find_element(By.LINK_TEXT,"Log").click() error

'''#1.1)locating matching with single elements'''

# elems=driver.find_elements(By.XPATH,"//input[@id='small-searchterms']")
# print(len(elems))
# elems[0].send_keys('mac-book air m1 chip')


'''#2.2)locating matching with multiple webelements'''

elems = driver.find_elements(By.XPATH,"//*[@class='footer']//a")
# print(len(elems)) #Sitemap
# elems[12].click()
# print(elems[10].text)

# for ele in elems:
#     print(ele.text)


'''#3.3)element no available then no such element excetion'''

elems = driver.find_elements(By.LINK_TEXT,"Log")
print(len(elems ))


time.sleep(10)
driver.close()
