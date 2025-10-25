from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
import time

driver=webdriver.Chrome()
driver.implicitly_wait(10)
webpage = driver.get('https://www.dummyticket.com/dummy-ticket-for-visa-application/')
driver.maximize_window()

driver.find_element(By.XPATH,"//*[@title='India']").click()
country_list=driver.find_elements(By.XPATH,"//ul[@class='select2-results__options']//li")
# print(len(country_list))

my_select = 'India'

all_country = []
for country in country_list:
    # print(country)
    all_country.append(country.text)
    if my_select == country.text:
        country.click()
        break


d = {'Name of country':all_country}
df= pd.DataFrame(d)
print(df)
# print(df.shape)
# df.to_csv('all_country_list.csv')

time.sleep(10)
driver.close()  