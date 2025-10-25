#swtich_to.window(windowID)

#current_window_handle --> gives us single window id
#window_handle --> gives us multiple window id




from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get('https://opensource-demo.orangehrmlive.com/web/index.php/auth/login')
driver.maximize_window()

driver.find_element(By.XPATH,"//*[text()='OrangeHRM, Inc']").click()
# id1 = driver.current_window_handle
all_id=driver.window_handles
# ['2627B2432E370A5B9A5A340A025728FA', 'A9728F42FB52D45EC9D0F7F3F5CD7498']
# ['E299886BE488C4BBB7AE20F3D87BF116', 'FC4F732EE842BA3DC3052B779DF3D56C']
#everytime click name will given by browser

# print(all_id)
#approach 1
# parentId = all_id[0]
# childId = all_id[1]

# # print(parentId,childId)

# driver.switch_to.window(childId)
# print(driver.title)

# driver.switch_to.window(parentId)
# print(driver.title)
















time.sleep(10)
driver.close()
