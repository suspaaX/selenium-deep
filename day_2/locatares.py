from selenium import webdriver
from selenium.webdriver.common.by import By
import time


driver=webdriver.Chrome()
driver.get("http://www.automationpractice.pl/index.php")
driver.maximize_window()
time.sleep(5)

'''#by id'''
# driver.find_element(By.ID,"search_query_top").send_keys("Blouse")
# driver.find_element(By.XPATH,"/html/body/div[1]/div[1]/header/div[3]/div/div/div[2]/form/button").click()

'''#by anchor tag'''
# driver.find_element(By.LINK_TEXT,"Women").click()
# driver.find_element(By.PARTIAL_LINK_TEXT,"Wom").click()

'''#by class'''

# slider=driver.find_elements(By.CLASS_NAME,"homeslider-container")
# print(len(slider))

'''#total link'''

# link=driver.find_elements(By.TAG_NAME,"a")
# print(link)
# print(len(link))

# time.sleep(60)
# driver.close()