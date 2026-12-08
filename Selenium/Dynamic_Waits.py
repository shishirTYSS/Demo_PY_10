from selenium.webdriver.chrome.webdriver import WebDriver as Chrome
from time import sleep
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


driver=Chrome()
driver.implicitly_wait(10)
driver.maximize_window()
# driver.get("https://www.amazon.in/")
# links=driver.find_elements("xpath","//div[@class='navFooterLinkCol navAccessibility']/div[.='Make Money with Us']/..//li")
# for link in links:
#     print(link.text)

driver.get("file:///C:/Users/SHISHIR/OneDrive/Desktop/ajaxy_page.html")
driver.find_element("name","typer").send_keys("Python")
driver.find_element('id',"green").click()
driver.find_element('name',"submit").click()
wait=WebDriverWait(driver,10)
wait.until(EC.visibility_of_element_located(("class name","label")))
print("It's Done")
