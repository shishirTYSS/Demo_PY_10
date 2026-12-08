# Decorators
from time import sleep,time

# def outer_func(func):
#     def inner_func(*args,**kwargs):
#         ----"Pre function task"-----
#         function Calling
#         ----"Post function task"-----
#     return inner_func

# 1. Sample Decorator
def sample_decorator(func): # spam=sample_decorator(spam)
    def wrapper(*args,**kwargs):
        print(f"Before Calling the Function")
        func(*args,**kwargs)
        print("After Calling the Function")
    return wrapper

##############################################
@sample_decorator
def spam(name,age):
    print(f"calling this function with {name},{age}")

# spam("jake",21)

##############################################
@sample_decorator
def spam2():
    print("Execute this spam2 function")

# spam2()
##############################################

# 2.Delay Decorator
def delay(func):
    def wrapper(*args,**kwargs):
        sleep(5)
        func(*args,**kwargs)
    return wrapper

@delay
def delayed_func():
    print("Executing after a small delay")

# delayed_func()

@delay
def delayed_func2():
    print("Executing delayed_func2 after a small pause")

# delayed_func2()

#########################################################
# 3.Execution time calculation
# def Calculate_execution_time(func):
#     def wrapper(*args,**kwargs):
#         start_time=time()
#         sleep(5)
#         func(*args,**kwargs)
#         end_time=time()
#         print(f"The total time taken is {end_time- start_time}")
#     return wrapper

# @Calculate_execution_time
# def Exe_time():
#     print("Executing spam function")
#
# Exe_time()

#############################################################

# 4. Pallindrome Decorator
def pallindrome(func):
    def wrapper(*args,**kwargs):
        result=func(*args,**kwargs)
        if isinstance(result,str):
            palli=result[::-1]
            if result == palli:
                return "It is pallindrome"
        return "It is not a pallindrome"
    return wrapper


@pallindrome
def call_back_func(string):
    return string

# print(call_back_func(["racecar"]))











