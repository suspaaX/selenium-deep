from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver= webdriver.Chrome()
driver.get('https://demo.nopcommerce.com/')
driver.maximize_window()
time.sleep(5)


'''attribute'''

# elem = driver.find_element(By.XPATH,"//input[@id='Email']")
# elem.clear()
# elem.send_keys("admin@yourstore.com")

# elem = driver.find_element(By.XPATH,"//input[@id='Password']")
# elem.clear()
# elem.send_keys("admin")

# # elem = driver.find_element(By.XPATH,"//button[@type='submit']").click()

# elem =driver.find_element(By.XPATH,"//label[@for='RememberMe']")

'''or'''

# driver.find_element(By.XPATH,"//input[@id='small-searchterms' or @class='search']").send_keys("mobile")


'''and'''

driver.find_element(By.XPATH,"//button[@type='submit' and @class='button-1']").click()


'''#contains() , starts-with() or start and stop'''


driver.find_element(By.XPATH,"//input[contains(@id,'searchterms')]").send_keys("mobile")

driver.find_element(By.XPATH,"//button[starts-with(@type,'submit')]").click()



'''#text()'''

# driver.find_element(By.XPATH,"//a[text()='Computers ']").click()


time.sleep(10)
driver.close()









'''# absolute xpath'''

# /html/body/div/div[1]/div/div[1]/div/div[1]/img

'''
# relative xpath'''

# //*[@id="app"]/div[1]/div/div[1]/div/div[1]/img

# //*[@id="app"]/div[1]/div/div[2]/img


'''# #write mannual absolute xpath'''


# html/body/div/div[1]/div[1]/div[2]/div[1]/ul/li[1]/a

'''# #write mannual relative xpath'''

# //input[@aria-label='Search store']
# //*[@aria-label='Search store']