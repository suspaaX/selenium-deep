from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException,ElementNotVisibleException,ElementNotSelectableException
import time

driver=webdriver.Chrome()
mywait=WebDriverWait(driver,10,poll_frequency=2,ignored_exceptions=[NoSuchElementException,
                                                   ElementNotVisibleException,
                                                   ElementNotSelectableException,
                                                   Exception])

driver.get('https://in.search.yahoo.com/')
# driver.get('https://www.google.com/')
driver.maximize_window()

# obj1=driver.find_element(By.XPATH,"//textarea[@class='gLFyf']")
obj1=driver.find_element(By.XPATH,"//input[@class='sbq']")
obj1.send_keys('selenium')
obj1.submit()


# searchlink = mywait.until(EC.presence_of_element_located((By.XPATH,"//h3[text()='Selenium']")))
searchlink = mywait.until(EC.presence_of_element_located((By.XPATH,"//a[@aria-label='Selenium']")))
searchlink.click()

time.sleep(10)
driver.close() 



'implict wait'
#start of code then apply time below code if avalable present if not wait for set time 
#better than time.sleep
#sync the program 
'time.sleep(10)'
#esy to use
#wait  for 1o sec if content is avail then if will also wait till max time
''

'explict wait'
#its complcated
#is based on condtion not time
#time is only for kill process

