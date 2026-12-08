from Selenium.Framework.POM.Homepage import HomePage
from Selenium.Framework.Utilities.Library import Wrapper



class RegisterPage(HomePage):
    click_male_gender=('id',"gender-male")
    click_female_gender=('id',"gender-female")
    enter_fname=('id',"FirstName")
    enter_lname=('id',"LastName")
    enter_email=('id',"Email")
    enter_pwd=('id',"Password")
    enter_cpwd=('id',"ConfirmPassword")
    click_register_btn=('id',"register-button")

    def Registartion_Process(self,*,gender,fname,lname,email,password,confirmpassword):
        wrapper=Wrapper(self.driver)
        if gender == 'male':
            wrapper.click_item(self.click_male_gender)
        elif gender == 'female':
            wrapper.click_item(self.click_female_gender)
        wrapper.enter_text(self.enter_fname,text=fname)
        wrapper.enter_text(self.enter_lname,text=lname)
        wrapper.enter_text(self.enter_email,text=email)
        wrapper.enter_text(self.enter_pwd,text=password)
        wrapper.enter_text(self.enter_cpwd,text=confirmpassword)
        wrapper.click_item(self.click_register_btn)


