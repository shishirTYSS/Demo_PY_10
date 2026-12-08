from time import sleep

import pytest
from selenium.webdriver.chrome.webdriver import WebDriver as Chrome

from Selenium.Framework.POM.Homepage import HomePage
from Selenium.Framework.POM.Registerpage import RegisterPage
from Selenium.Framework.Utilities.Library import Excel_data

result=Excel_data(filename=r"C:\Users\SHISHIR\OneDrive\Desktop\Register_Data.xlsx",sheetname="Register")

headers=result[0]
data=result[1]


@pytest.mark.parametrize(headers,data)
def test_registration(Setup_Teardown,Gender,Firstname,Lastname,Email,Password,Confirmpassword):
    homepage=HomePage(Setup_Teardown)
    homepage.click_Register()
    registerpage=RegisterPage(Setup_Teardown)
    registerpage.Registartion_Process(gender=Gender,fname=Firstname,lname=Lastname,email=Email,password=Password,confirmpassword=Confirmpassword)

