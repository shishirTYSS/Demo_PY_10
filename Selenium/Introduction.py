from time import sleep
from selenium.webdriver.chrome.webdriver import WebDriver as Chrome
from selenium.webdriver.firefox.webdriver import WebDriver as Firefox
from selenium.webdriver.edge.webdriver import WebDriver as Edge

driver=Chrome()
driver.get("https://www.selenium.dev/")
driver.maximize_window()
sleep(5)
print(driver.current_url)
print(driver.title)
