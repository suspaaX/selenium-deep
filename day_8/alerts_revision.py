from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get('https://the-internet.herokuapp.com/javascript_alerts')
driver.maximize_window()

driver.find_element(By.XPATH,"//button[text()='Click for JS Prompt']").click()
alert_handle=driver.switch_to.alert

print(alert_handle.text)

alert_handle.send_keys("testing ok")
time.sleep(5)

# for send text popup
# alert_handle.accept()


# for cancel popup
alert_handle.dismiss()


time.sleep(10)
driver.close()


#swtich_to.alert

#alert.text()
#alert.accept()
#alert.dismiss()