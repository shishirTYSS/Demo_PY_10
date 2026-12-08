import time


# def func_name(parameters):
#     Statement_Block
#
# func_name(arguments)

def run_hello():
    for _ in range(0,6):
        print("Hello")

# run_hello()

# def greet():
#     print("hello steve")
# greet()

# def greet():
#     name=input('Enter the name')
#     print(f"hello {name}")
# greet()


# def greet(name):
#     print(f"hello {name}")
#
# greet("John")


# Positional Arguments
# def greet(first_name,last_name):
#     print(f"hello {first_name} {last_name}")
#
# greet("John","Smith")


# Default Arguments
def greet(first_name,last_name="Smith"):
    print(f"hello {first_name} {last_name}")

# greet("John","Cena")


# def greet(first_name,last_name="Smith"):
#     print(f"hello {first_name} {last_name}")
#
# greet(last_name="Cena",first_name="John")

# variable length arguments
# 1.Positional only Variable length args
def numbers(*args):
    print(args)

# numbers(10,20,30,40,50,60,70,80,90,'numbers')

# 2.Keyword only variable length arguments
def numbers(*args,**kwargs):
    print(args,kwargs)

# numbers(10,20,30,40,50,60,70,80,90,num='numbers',name='amrutha')

# 3.Combination of both Positional,keyword and variable length args
def numbers(first_name,args,**kwargs):
    print(first_name,args,kwargs)

# numbers(10,20,30,40,50,60,70,80,90,num='numbers',name='amrutha',last_name='Jose',loc='Kerala')

# return

def sample(*name):
    return f"Welcome {name}, How are you feeling today?"

# print(sample("John"))
#
# func=sample("David")
# print(func)

# def sample_(name):
#     if isinstance(name,str):
#         return f"Welcome {name}, How are you feeling today?"
#     print("Sorry we cannot welcome you")
#
# print(sample_("John"))

















