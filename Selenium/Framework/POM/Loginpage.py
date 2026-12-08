from Selenium.Framework.POM.Homepage import HomePage
from Selenium.Framework.Utilities.Library import Wrapper


class LoginPage(HomePage):
    email_txtfld=('id',"Email")
    pwd_txtfld=('id',"Password")
    click_login_btn=('xpath',"//input[@value='Log in']")


    def Login_Process(self,email,password):
        wrapper=Wrapper(self.driver)
        wrapper.enter_text(self.email_txtfld,text=email)
        wrapper.enter_text(self.pwd_txtfld,text=password)
        wrapper.click_item(self.click_login_btn)

