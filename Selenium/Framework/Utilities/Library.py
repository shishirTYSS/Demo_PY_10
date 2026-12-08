from fileinput import filename

from selenium.webdriver.chrome.webdriver import WebDriver as Chrome
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from openpyxl import load_workbook

def Excel_data(*,filename,sheetname):
    workbook=load_workbook(filename=filename)
    sheet=workbook[sheetname]

    rows=sheet.iter_rows()
    first_value=next(rows)
    headers=""
    for header in first_value:
        if header != first_value[-1]:
            headers+=header.value+','
        else:
            headers+=header.value

    data=[]
    for row in rows:
        li=[]
        for data_ in row:
            li.append(data_.value)
        data.append(tuple(li))


    return headers,data

print(Excel_data(filename=r"C:\Users\SHISHIR\OneDrive\Desktop\Register_Data.xlsx",sheetname="Register"))






def Wait(func):
    def inner(*args,**kwargs):
        instance=args[0]
        locator=args[1]
        wait=WebDriverWait(instance.driver,10)
        wait.until(EC.visibility_of_element_located(locator))
        return func(*args,**kwargs)
    return inner


class Wrapper:
    def __init__(self,driver):
        self.driver=driver

    def wait_implicitly(self,timeout):
        self.driver.implicitly_wait(timeout)

    @Wait
    def click_item(self,locator):
        self.driver.find_element(*locator).click()

    @Wait
    def enter_text(self,locator,*,text):
        self.driver.find_element(*locator).clear()
        self.driver.find_element(*locator).send_keys(text)
    @Wait
    def list_box(self,locator,text):
        element=self.driver.find_element(*locator)
        select=Select(element)
        select.select_by_visible_text(text)
    @Wait
    def mouse_hover(self,locator):
        action=ActionChains(self.driver)
        element=self.driver.find_element(*locator)
        action.move_to_element(element).perform()

    @Wait
    def Drag_and_drop(self,source_locator,target_locator):
        action = ActionChains(self.driver)
        source=self.driver.find_element(*source_locator)
        target=self.driver.find_element(*target_locator)
        action.drag_and_drop(source,target).perform()


    def Handle_Window(self,window_index):
        all_windows=self.driver.window_handles
        self.driver.switch_to.window(all_windows[window_index])


    def switch_to_parent_window(self):
        self.driver.switch_to.parent_frame()











