# Exception Handelling
# 1.try
# 2.except
# 3.else
# 4.finally

def Division(a,b):
    try:
        res=a/b
        print(res)
    except ZeroDivisionError:
        print("You cannot divide a number with zero")
    except TypeError:
        print("please enter proper values")
    else:
        print("Executed Successfully")
    finally:
        print("Done")

# Division(4,2)


# try:
#     number=int(input("Enter the number you want"))
#     print(number)
# except ValueError:
#     number_=int(input("Enter the number properly this time"))
#     print(number_)
# else:
#     print("Execution Successful")
# finally:
#     print("Execution Done")






