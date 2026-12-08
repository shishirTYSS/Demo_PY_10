# Locator Strategies
# 1.Id
# 2.Name
# 3.Class Name
# 4.Tag Name
# 5.Link Text
# 6.Partial Link Text
# 7.CSS Selector
# 8.Xpath
from operator import contains
from time import sleep
from selenium.webdriver.chrome.webdriver import WebDriver as Chrome
from selenium.webdriver.common.bidi.browsing_context import XPathLocator

driver=Chrome()
# driver.get("https://demowebshop.tricentis.com/")
driver.maximize_window()
# driver.find_element('partial link text',"Regi").click()
# sleep(2)
# driver.find_element('id',"gender-male").click()
# driver.find_element('id',"FirstName").send_keys("bill")
# driver.find_element("id",'LastName').send_keys("gates")
# driver.find_element('name','Email').send_keys("bill321@gmail.com")
# sleep(2)
# driver.find_element('id',"Password").send_keys("bill@123")
# driver.find_element('id',"ConfirmPassword").send_keys('bill@123')
# driver.find_element('id',"register-button").click()
# sleep(2)

# CSS Selector
# tag_name[attribute_name='attribute_value']

driver.find_element('css selector',"a[class='ico-login']").click()
sleep(2)
driver.find_element('css selector',"input[name='Email']").send_keys("bill321@gmail.com")
sleep(2)
driver.find_element('css selector',"input[id='Password']").send_keys("bill@123")
sleep(2)
driver.find_element('css selector',"input[value='Log in']").click()
sleep(2)

# XPath


# <html>
#     <head>
#         <body>
#         <div>text</div>
#         <div>attribute='value'</div>
#             <a>href='link'</a>
#             <a>href='link1'</a>
#             <div>
#                 <div>data</div>
#             </div>
#             <div>data</div>
# Absolute Xpath

# /  Single Forward Slash --> Immediate Child
# html/head/body/div[2]/a  --> Absolute Xpath
# html/head/body/div[2]/div[1]

#######################################
# Relative Xpath
# //   Double Forward Slash --> Any Child
# //tag_name[@attribute_name='attribute_value']

# //a[@href='link1']

# driver.find_element("xpath","//a[text()='Register']").click()
# driver.find_element("xpath","//input[@value="F"]").click()

# Xpath By Attribute
# //tag_name[@attribute_name='attribute_value']

# Xpath By text()
# //tag_name[text()='text_value']
# //tag_name[.='text_value']

# Xpath By Contains
# //tag_name[contains(@attribute_name,'attribute_value')]

# Xpath By Axes
# following::
# preceding::
# child::
# ancestor::
# parent::
# sibling::

#############################################################

# Independent and Dependent Xpath
# // --> Any Child
# /.. --> Immediate Parent

# elements=driver.find_elements("xpath","//div[@class='column customer-service']//a")
# for element in elements:
#     print(element.text)



driver.get("https://www.amazon.in/s?k=iphone+18+pro&crid=MMBM9XRXFWZ4&sprefix=iphonr%2Caps%2C506&ref=nb_sb_ss_mvt-t11-ranker_2_6")
iphones=driver.find_elements("xpath","//h2[@class='a-size-medium a-spacing-none a-color-base a-text-normal']//span")
for iphone in iphones:
    print(iphone.text)













