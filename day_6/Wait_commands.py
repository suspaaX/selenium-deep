from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
# driver.implicitly_wait(10)

driver.get('https://in.search.yahoo.com/')
driver.maximize_window()

elem = driver.find_element(By.XPATH,"//input[@class='sbq']")
elem.send_keys('selenium')
elem.submit()

# time.sleep(5)

driver.find_element(By.XPATH,"//a[@aria-label='Selenium']").click()

# time.sleep(10)
driver.close()


# time.sleep(time)

'''
1] permoance is poor
2] if scirpt is not avable still waiting time
'''


# implict wait
# explict wait


#####wapas implict karn hai########
#####wapas explict karn hai########