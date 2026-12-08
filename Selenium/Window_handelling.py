from selenium.webdriver.chrome.webdriver import WebDriver as Chrome
from time import sleep

driver=Chrome()
driver.maximize_window()
driver.get("https://testautomationpractice.blogspot.com/")

# Switching between tabs
# driver.find_element("xpath","//button[.='New Tab']").click()
# sleep(2)
# tabs=driver.window_handles
# parent=tabs[0]
# driver.switch_to.window(parent)
# sleep(2)
# driver.switch_to.window(tabs[1])
# sleep(2)

# Switching between child_browsers
driver.find_element("id","PopUp").click()
child_browsers=driver.window_handles
# parent=child_browsers[0]
# print(parent)
# sleep(5)
# driver.switch_to.window(child_browsers[0])
# sleep(5)
# driver.switch_to.window(child_browsers[1])
# sleep(5)














