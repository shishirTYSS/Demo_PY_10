class Employee:
    company_name="XYZ_Group"
    company_add="Bangalore"

    def __init__(self,_name,_age,_email,_pay=500):
        self.name=_name    # e1.name='Bill'             e2.name='Steve'
        self.age=_age      # e1.age=21
        self.email=_email  # e1.email='bill@gmail.com'
        self.pay=_pay      # e1.pay=1000

    def Employee_details(self):
        print(self.Projects())
        return (f"The Employee {self.name} is {self.age}"
                f" years old and gets paid annualy ${self.pay}")

    @classmethod
    def Company_detials(cls):
        print(cls.Projects())
        return (f"The name of the company is {cls.company_name} "
                f"and is located in {cls.company_add}")


    def Edit_Employee_Salary(self,new_pay):
        self.pay=new_pay

    @classmethod
    def Edit_Company_Location(cls,new_location):
        cls.company_add=new_location


    @staticmethod
    def Projects():
        return f"The Employees are currently working in different projects"


e1=Employee('Bill',21,'bill@gmail.com',1000)
e2=Employee('steve',25,'steve@gmail.com')
# print(e1.__dict__)
# print(e2.__dict__)

# print(e1.name)
# print(e1.age)
# print(e1.email)
# print(e1.pay)

# e3=Employee()
# print(e3.__dict__)

# print(e1.name)                  #instance.instance_variable
# print(e2.name)

# print(e1.company_name)          #instance.class_variable
# print(e2.company_name)


# print(Employee.company_name)    #classname.class_variable
# print(Employee.company_add)

########################################################################
# Two Ways in which you can invoke the Instance methods
# print(e1.Employee_details())    #instance.instance_method()
# print(e2.Employee_details())
# e1.Edit_Employee_Salary(2000)
# print(e1.pay)
# print(e1.Employee_details())

# print(Employee.Employee_details(e1))   #classname.instance_method(instance)
# print(Employee.Employee_details(e2))

#########################################################################

# To invoke class methods
# print(Employee.Company_detials())
# print(Employee.__dict__)
# Employee.Edit_Company_Location("Delhi")
# print(Employee.company_add)
# print(Employee.Company_detials())
#
# print(Employee.__dict__)
# print(Employee.Projects())

########################################################################
# Inheritance
# Single Level Inheritance
class HeadQuaters:
    company_name = "XYZ_Group"
    company_add = "California"

    def __init__(self, _name, _age, _email, _pay=500):
        self.name = _name  # e1.name='Bill'             e2.name='Steve'
        self.age = _age  # e1.age=21
        self.email = _email  # e1.email='bill@gmail.com'
        self.pay = _pay  # e1.pay=1000

    def HQ_Employee_details(self):
        return (f"The Employee {self.name} is {self.age}"
                f" years old and gets paid annualy ${self.pay}")

    @classmethod
    def HQ_Company_detials(cls):
        return (f"The name of the company is {cls.company_name} "
                f"and is located in {cls.company_add}")

    def Edit_HQ_Employee_Salary(self, new_pay):
        self.pay = new_pay

    @classmethod
    def Edit_HQ_Company_Location(cls, new_location):
        cls.company_add = new_location

# print(HeadQuaters.company_add)

# Single-Level Inheritance
class RegionalBranch_01(HeadQuaters):
    company_add = "Bangalore"

    def __init__(self,_name,_age,_email,_pay,country_code):
        self.country=country_code
        super().__init__(_name,_age,_email,_pay)

    @classmethod
    def Edit_Reg_Company_Location(cls, new_location):
        super().Edit_HQ_Company_Location(new_location)


# e1_reg01=RegionalBranch_01('Jack',30,'jack123@gmail.com',1000,"+91")
# print(e1_reg01.name)
# print(e1_reg01.Employee_details())

# print(RegionalBranch_01.company_add)
# RegionalBranch_01.Edit_Reg_Company_Location("Bengaluru")
# print(RegionalBranch_01.company_add)

# Multi-Level Inheritance
class ZonalBranch(RegionalBranch_01):
    company_add = "Rajajinagar"

    def __init__(self,_name,_age,_email,_pay,_country_code):
        super().__init__(_name,_age,_email,_pay,_country_code)


# z1=ZonalBranch('George',45,'george@gmail.com',5000,'080')
# print(z1.HQ_Employee_details())

#Hierarchial Inheritance
class ZonalBranch(HeadQuaters):
    company_add = "Rajajinagar"

    def __init__(self,_name,_age,_email,_pay,_country_code):
        super().__init__(_name,_age,_email,_pay,_country_code)

    def Zonal_Employee_Details(self):
        super().HQ_Employee_details()

    @classmethod
    def Zonal_Company_Details(cls):
        super().HQ_Company_detials()

    def Edit_Zonal_Employee_Salary(self,new_pay):
        if self.pay < 10000:
            super().Edit_HQ_Employee_Salary(new_pay)

    @classmethod
    def Edit_Zonal_Company_Details(cls,new_location):
        if isinstance(new_location,str):
            super().HQ_Company_detials(new_location)

#######################################################################

class HeadQuaters:
    company_name = "XYZ_Group"
    company_add = "California"

    def __init__(self, _name, _age, _email, _pay=500):
        self.name = _name  # e1.name='Bill'             e2.name='Steve'
        self.age = _age  # e1.age=21
        self.email = _email  # e1.email='bill@gmail.com'
        self.pay = _pay  # e1.pay=1000
        print("This is HQ Init")

    def HQ_Employee_details(self):
        return "HQ_Employee_Details"
    @classmethod
    def HQ_Company_detials(cls):
        return "HQ_Company-Details"


class RegionalBranch(HeadQuaters):
    company_name = "XYZ_Group"
    company_add = "California"

    def __init__(self, _name, _age, _email, _pay=500):
        self.name = _name  # e1.name='Bill'             e2.name='Steve'
        self.age = _age  # e1.age=21
        self.email = _email  # e1.email='bill@gmail.com'
        self.pay = _pay  # e1.pay=1000
        print("This is Regional Init")

    # def HQ_Employee_details(self):
    #     return "regional_Employee-details"

    @classmethod
    def HQ_Company_detials(cls):
        return "regional_company_details"


class ZonalBranch(RegionalBranch,HeadQuaters):
    company_name = "XYZ_Group"
    company_add = "California"

    def __init__(self, _name, _age, _email, _pay=500):
        self.name = _name  # e1.name='Bill'             e2.name='Steve'
        self.age = _age  # e1.age=21
        self.email = _email  # e1.email='bill@gmail.com'
        self.pay = _pay  # e1.pay=1000

    # def HQ_Employee_details(self):
    #     return "Zonal_Employee_detials"

    @classmethod
    def HQ_Company_detials(cls):
        return "Zonal_Company_details"


class Employee(ZonalBranch,RegionalBranch):
    def __init__(self,empid,empdesg):
        self.empid=empid
        self.empdesg=empdesg

    # def HQ_Employee_details(self):
    #     return "Employee Details"

# e1=Employee("XYZ024",'Testing')
# print(e1.HQ_Employee_details())


# Method Overloading is not possible in Python
class Spam:
    def __init__(self,a):
        self.a=a

    def sample(self,num):
        return num

    def sample(self,num1,num2):
        return num1,num2

    def sample(self,num1,num2,num3):
        return num1


# s=Spam(10)
# s.sample(10)    Not Possible because it expects 3 arguments but only 1 was given or passed

#####################################################################

# Encapsulation
class HeadQuaters01:
    company_name = "XYZ_Group"
    company_add = "California"

    def __init__(self, name, age, email, pay=500):
        self.name = name  # e1.name='Bill'             e2.name='Steve'
        self._age = age  # e1.age=21
        self.email = email  # e1.email='bill@gmail.com'
        self.__pay = pay  # e1.pay=1000

    def HQ_Employee_details(self):
        return (f"The Employee {self.name} is {self.age}"
                f" years old and gets paid annualy ${self.pay}")

    @classmethod
    def HQ_Company_detials(cls):
        return (f"The name of the company is {cls.company_name} "
                f"and is located in {cls.company_add}")

    def Edit_HQ_Employee_Salary(self, new_pay):
        self.pay = new_pay

    @classmethod
    def Edit_HQ_Company_Location(cls, new_location):
        cls.company_add = new_location

e1=HeadQuaters01("Will",22,"will@gmial.com",5000)
# print(e1.__dict__)
print(e1.name)
print(e1._age)
print(e1.__pay)
