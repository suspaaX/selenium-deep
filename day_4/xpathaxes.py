from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://money.rediff.com/losers")
driver.maximize_window()
time.sleep(2)


'''#self'''

# elem=driver.find_element(By.XPATH,"//a[text()='Ola Electric Mobilit']/self::a").text

# print(elem)

'''#parent'''

# get_txt = driver.find_element(By.XPATH,"//a[text()='MTNL']/parent::td").text

# print(get_txt)

'''#childs'''


# childs= driver.find_elements(By.XPATH,"//a[text()='Lloyds Enterprises']/ancestor::tr/child::td")
# print(len(childs))


# text = []
# for ele in childs:
#    text.append(ele.text)

# print(text)
'''
#ancestors'''

# ancestor = driver.find_element(By.XPATH,"//a[text()='Dynamic Cables']/ancestor::tr")
# print(ancestor)

# descendant = driver.find_elements(By.XPATH,"//*[text()='Dynamic Cables']/ancestor::tr/descendant::*")
# print(len(descendant))#10


'''# following'''
# following = driver.find_elements(By.XPATH,"//*[text()='Dynamic Cables']/ancestor::tr/following::*")
# print(len(following))#18180

'''# following-sibling'''

# following_sibling = driver.find_elements(By.XPATH,"//*[text()='Dynamic Cables']/ancestor::tr/following-sibling::*")

# print(len(following_sibling))



# preceding = driver.find_elements(By.XPATH,"//*[text()='Dynamic Cables']/ancestor::tr/preceding::*")
# print(len(preceding))


# preceding_sibling =  driver.find_elements(By.XPATH,"//*[text()='Dynamic Cables']/ancestor::tr/preceding-sibling::*")
# print(len(preceding_sibling))






time.sleep(10)
driver.close()


































#xpath axes


                     #ancerts

   #ancestots       # parent        #following

#ancestots-siblings  # self     #following-siblings

                    # child

                 # descendant




'''
self
parent
child
ancestors
descendant


following
following-sibling


preceding
preceding-sibling
'''


