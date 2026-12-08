from selenium.webdriver.chrome.webdriver import WebDriver as Chrome
from time import sleep

driver=Chrome()
driver.implicitly_wait(10)
driver.maximize_window()
driver.get("https://demoapps.qspiders.com/ui/frames/nested?sublist=1")

# iframe=driver.find_element("xpath","//iframe[@class='w-full h-96']")
# driver.switch_to.frame(iframe)
# driver.find_element("xpath","//input[@id='username']").send_keys("Username")
# password=input("Enter the password")
# driver.find_element("xpath","//input[@id='password']").send_keys(password)
# driver.find_element("id","submitButton").click()

# outer_iframe=driver.find_element("xpath","//iframe[@class='w-full h-96']")
# driver.switch_to.frame(outer_iframe)
# email=driver.find_element("xpath","//p[.='Admin@gmail.com']").text
# nested_iframe=driver.find_element("xpath","//div[@class='form_container']/iframe")
# driver.switch_to.frame(nested_iframe)
# driver.find_element("id","email").send_keys(email)
# driver.switch_to.parent_frame()
# passwords_texts=driver.find_elements("xpath","//p[.='Admin@1234']")
# password=passwords_texts[0].text
# driver.switch_to.frame(nested_iframe)
# driver.find_element("id","password").send_keys(password)
# driver.switch_to.parent_frame()
# confirm_iframe=driver.find_element("xpath","(//div[@class='form-group']/iframe)[4]")
# driver.switch_to.frame(confirm_iframe)
# driver.find_element("xpath","//input[@id='confirm']").send_keys("password")
# driver.find_element('id',"submitButton").click()
# sleep(5)

