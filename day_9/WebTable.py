from selenium import webdriver
from selenium.webdriver.common.by import By
import time


driver = webdriver.Chrome()
driver.get('https://testautomationpractice.blogspot.com/')
driver.maximize_window()



'''requirments'''
#1)count no. rows and columns
#2)read specfic row and column data
#3)read all the row and column data
#4)read data based on condition i.e (List book name whose author is 'mukesh') 


'''#1)count no rows and columns'''


tb = driver.find_elements(By.XPATH,"//table[@name='BookTable']")
tb_row = driver.find_elements(By.XPATH,"//table[@name='BookTable']//tr")
tb_col = driver.find_elements(By.XPATH,"//table[@name='BookTable']//tr[1]//th")
# print(len(tb_row))
# print(len(tb_col))


'''#2)read specfic row and column data'''


#Master In Selenium 'autho mukesh'select this value


tb_data = driver.find_element(By.XPATH,"//table[@name='BookTable']//tbody//tr[5]//td[1]")


# print(tb_data.text)


'''#3)read all the row and column data'''


# elems=driver.find_elements(By.XPATH,"//table[@name = 'BookTable']//tbody")

# for item in driver.find_elements(By.XPATH,"//table[@name = 'BookTable']//tbody"):

# for r in range(2,len(tb_row)+1):
#     for c in range(1,len(tb_col)+1):
#         tb_data = driver.find_element(By.XPATH,"//table[@name='BookTable']//tbody//tr["+str(r)+"]//td["+str(c)+"]").text
#         print(tb_data,end=" ")
#     print()


'''#4)read data based on condition i.e (List book name whose author is 'mukesh') '''

whose_author = 'Mukesh'



for r in range(2,len(tb_row)+1):
    all_author = driver.find_element(By.XPATH,"//table[@name='BookTable']//tbody//tr["+str(r)+"]//td[2]").text


    if all_author ==  whose_author:
        book_name = driver.find_element(By.XPATH,"//table[@name='BookTable']//tbody//tr["+str(r)+"]//td[1]").text
        print(book_name+"  :      "+whose_author)

   
        





time.sleep(10)
driver.close()