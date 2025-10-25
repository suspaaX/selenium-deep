from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver=webdriver.Chrome()
driver.implicitly_wait(10)
driver.get('https://opensource-demo.orangehrmlive.com/')
driver.maximize_window()

#send_keys
driver.find_element(By.XPATH,"//input[@placeholder='Username']").send_keys('Admin')
driver.find_element(By.XPATH,"//input[@placeholder='Password']").send_keys('admin123')

#click
driver.find_element(By.XPATH,"//button[@type='submit']").click()

# admin
driver.find_element(By.XPATH,"//ul[@class='oxd-main-menu']/li[1]/a").click()

# #status-block
# statuses = driver.find_elements(By.XPATH,"//div[@class='oxd-table-body']/div/div/div[5]")
# user_roles = driver.find_elements(By.XPATH,"//div[@class='oxd-table-body']/div/div/div[2]")

# for status in statuses:
#     total_active = status.text
#     break

# user_role_status_admin = 'Admin'
# user_role_status_ess = 'ESS'

# for user_role in user_roles:
#     total_user_role = (user_role.text)
#     if user_role_status_admin == user_role.text:
#         admin = user_role_status_admin
#         break
# print(len(user_role_status_admin))
# print()

# print(len(total_user_role))
# print(len(total_active))

#total row

# row = driver.find_elements(By.XPATH,"//div[@class='oxd-table-body']/div/div/div[5]")

# print(len(row))

# count = 0
# for i in row:
#     status=driver.find_element(By.XPATH,"//div[@class='oxd-table-body']/div/div/div[5]").text
#     if status == 'Enabled':
#         count = count + 1

# print("total no of status:",len(row))
# print("total no of enable status:",count)
# print("total no of disanable status:",len(row)-count)

#assignment
#------------------------
#print user name along with the user role if the role is ESS...




for i in driver.find_elements(By.XPATH,"//div[@class='oxd-table-body']/div/div/div[3]"):
    user_role = driver.find_element(By.XPATH,"//div[@class='oxd-table-body']/div/div/div[3]").text
    if user_role=='Admin':
        print("user role where status Admin is:",driver.find_element(By.XPATH,"//div[@class='oxd-table-body']/div/div/div[2]").text)
    else:
        print("user role where status ESS is:",driver.find_element(By.XPATH,"//div[@class='oxd-table-body']/div/div/div[2]").text)

# print("admin is:",admin)
# print("ess is:",ess_name)      


# print("total no of status:",len(user_role))  
# print("total no of ess status:",count)  
# print("total no of admin status:",len(user_role)-count)  
# print("total no of status:",len(user_role)-count)        

















time.sleep(10)
driver.close()





