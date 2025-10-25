from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
import time

driver = webdriver.Chrome()
driver.get('https://www.countries-ofthe-world.com/flags-of-the-world.html')
driver.maximize_window()

#1.scrolling by pixel

# driver.execute_script("window.scrollBy(0,3000)","")
# value = driver.execute_script("return window.pageYOffset;")
# print("number of pixel moved:",value)


#2.scrolling by till element is visible

# flag= driver.find_element(By.XPATH,"//img[@alt='Flag of India']")
# driver.execute_script("arguments[0].scrollIntoView();",flag)
# value = driver.execute_script("return window.pageYOffset;")
# print("number of pixel moved:",value)

#3.scrolling by starting postion
driver.execute_script("window.scrollBy(0,document.body.scrollHeight)")
value = driver.execute_script("return window.pageYOffset;")
print("number of pixel moved:",value)

time.sleep(10)

driver.execute_script("window.scrollBy(0,-document.body.scrollHeight)")
value = driver.execute_script("return window.pageYOffset;")
print("number of pixel moved:",value)













time.sleep(10)
driver.close()