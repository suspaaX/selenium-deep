from selenium import webdriver
import time

driver=webdriver.Chrome()
driver.get('https://opensource-demo.orangehrmlive.com/web/index.php/auth/login')
driver.maximize_window()


print(driver.title)
print(driver.current_url)
print(driver.page_source)

time.sleep(10)
driver.close()







'''Commands'''
#application commands
#conditional commands
#browser commands
# Navigational commands




'''application commands'''
#get
#title
#page_source
#current_url

'''conditional commands'''
#is_displayed
#is_selected
#is_enable

'''browser commands'''

#close()-close single window
#quit()-close all window

'''Navigational commands'''
#refresh()
#forward()
#backward()


'''find element vs find elements'''