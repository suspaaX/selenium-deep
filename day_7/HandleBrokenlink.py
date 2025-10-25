from selenium import webdriver
from selenium.webdriver.common.by import By
import requests
import time


driver = webdriver.Chrome()
driver.get('http://www.deadlinkcity.com/')
driver.maximize_window()

links = driver.find_elements(By.XPATH,"//a")
print(len(links))

count = 0

for link in links:
    url = link.get_attribute('href')

    try:
        res=requests.head(url)
    except :
        None

    
    if res.status_code>=400:
        print(url,"link is broken...")
        count = count +1
        
    else:
        print(url,"link is working...")


print("working link is ",len(links)-count)
print("broken link is ",count)

time.sleep(10)
driver.quit()
