from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get('https://the-internet.herokuapp.com/javascript_alerts')
driver.maximize_window()
time.sleep(5)


driver.find_element(By.XPATH,"//*[@onclick='jsPrompt()']").click()


'''open alert wind #function---swtich to alert'''


alert_window=driver.switch_to.alert
# print(alert_window.text)
alert_window.send_keys("this is testing")



time.sleep(5)
alert_window.accept()
# alert_window.dismiss()


time.sleep(10)
driver.close()


'''important function to handle popup windows'''

#switch_to.alert
#alert()
#dismiss()




'''#skip userid password skipppp authentication issueeee'''