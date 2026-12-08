from time import sleep

from Selenium.Framework.Utilities.Library import Wrapper
from selenium.common.exceptions import NoSuchElementException


class HomePage:
    click_register_link=('class name','ico-register')
    click_login_link=('class name','ico-login')
    email_link=("xpath","//a[.='samjack@gmail.com']")


    def __init__(self,driver):
        self.driver=driver

    def click_Register(self):
        wrapper=Wrapper(self.driver)
        wrapper.click_item(self.click_register_link)

    def click_Login(self):
        wrapper=Wrapper(self.driver)
        wrapper.click_item(self.click_login_link)


    def is_logged_in(self):
        for _ in range(5):
            try:
                self.driver.find_element(*self.email_link).is_displayed()
                return True
            except NoSuchElementException:
                sleep(2)
                continue
        return False
