from time import sleep

from selenium.webdriver.chrome.webdriver import WebDriver as Chrome
from selenium.webdriver.common.action_chains import ActionChains


driver=Chrome()
driver.maximize_window()
driver.implicitly_wait(10)
# driver.get("https://demoapps.qspiders.com/ui/mouseHover/tab?sublist=3")
# Mouse hover
actions=ActionChains(driver)
# mens=driver.find_element("xpath","//li[@class='Men p-4 relative']")
# actions.move_to_element(mens).perform()


# Scroll to element
# driver.get("https://demowebshop.tricentis.com/")
# my_account=driver.find_element("xpath","//h3[.='My account']")
# actions.scroll_to_element(my_account).perform()
# sleep(5)

# Drag and Drop
# driver.get("https://demoapps.qspiders.com/ui/dragDrop/dragToCorrect?sublist=2")
# draggable=driver.find_element("xpath","//div[.='Mobile Charger']")
# droppable=driver.find_element('xpath',"//div[@class='drop-column  min-h-[200px] bg-slate-100']")
# actions.drag_and_drop(draggable,droppable).perform()
# sleep(5)

# Double Click & Right Click
# driver.get("https://testautomationpractice.blogspot.com/#")
# button=driver.find_element("xpath","//button[.='Copy Text']")
# actions.double_click(button).perform()
# sleep(5)
# actions.context_click(button).perform()

# Click & Hold
# driver.get("https://demoapps.qspiders.com/ui/clickHold?sublist=0")
# element=driver.find_element("id","circle")
# actions.click_and_hold(element).perform()
# sleep(5)

