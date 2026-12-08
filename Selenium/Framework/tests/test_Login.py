from time import sleep
from selenium.webdriver.chrome.webdriver import WebDriver as Chrome
from Selenium.Framework.POM.Loginpage import LoginPage
from Selenium.Framework.POM.Homepage import HomePage
from Selenium.Framework.POM.Registerpage import RegisterPage
import pytest
from Selenium.Framework.Utilities.Library import Excel_data



# headers="email,password"
# data=[
#     ('samjack@gmail.com','sam@123'),
#     ('bill@gmail.com','bill@123'),
#     ('steve.jobs@gmail.com','steve@123')
# ]


class TestLogin:
    ...
    # @pytest.mark.smoke
    # @pytest.mark.regression
    # @pytest.mark.parametrize(headers,data)
    # def test_login(self,Setup_Teardown,email,password):
    #     homepage=HomePage(Setup_Teardown)
    #     homepage.click_Login()
    #     loginpage = LoginPage(Setup_Teardown)
    #     loginpage.Login_Process(email,password)
    #     assert homepage.is_logged_in() == True




