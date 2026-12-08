from selenium.webdriver.chrome.webdriver import WebDriver as Chrome
from selenium.webdriver.support.select import Select
from time import sleep
driver=Chrome()
driver.maximize_window()
driver.implicitly_wait(10)
driver.get("https://demowebshop.tricentis.com/desktops")
dropdown=driver.find_element('xpath',"//select[@id='products-orderby']")
select=Select(dropdown)
sleep(5)
# select.select_by_visible_text("Name: Z to A")
# sleep(5)
# select.select_by_index(3)
# sleep(5)
select.select_by_value("https://demowebshop.tricentis.com/desktops?orderby=11")
sleep(2)
