from time import sleep

from selenium.webdriver.chrome.webdriver import WebDriver as Chrome


driver=Chrome()
driver.maximize_window()
driver.get('https://testautomationpractice.blogspot.com/')
driver.find_element("id","alertBtn").click()
sleep(2)
print(driver.switch_to.alert.text)
driver.switch_to.alert.accept()
######################################################################
sleep(2)
driver.find_element("xpath","//button[.='Confirmation Alert']").click()
sleep(2)
driver.switch_to.alert.dismiss()
sleep(2)
########################################################################
driver.find_element("id","promptBtn").click()
sleep(2)
driver.switch_to.alert.send_keys("John")
sleep(2)
driver.switch_to.alert.accept()
sleep(5)
##########################################################################