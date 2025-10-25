
from selenium.webdriver.support.select import Select
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get('https://practice.expandtesting.com/dropdown')
driver.maximize_window()



# country_select = Select(driver.find_element(By.XPATH,"//select[@id='country']"))
# country_select.select_by_visible_text('India')
# country_select.select_by_value('ARM')
# country_select.select_by_index(45)

 

all_options= Select(driver.find_element(By.XPATH,"//select[@id='country']"))


items = all_options.options
# print(len(items))#252


# for item in items:
#     print(item.text)



'''select country without using built-in function'''

# for item in items:
#     if item.text == 'India':
#         item.click()



'''capture element without select function'''

items2 = driver.find_elements(By.XPATH,"//*[@id='country']/option")

print(len(items2))
for itm in items2:
    print(itm.text)



time.sleep(2)
driver.close()


'''assignments '''

