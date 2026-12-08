def square_of(num):
    return num ** 2

# print(square_of(6))

# lambda args:expression
square_=(lambda num:num**2)
# print(square_(5))
# print(square_of(4))

# sum_of=(lambda num1,num2,num3:num1+num2+num3)
# print(sum_of(2,4,6))

######################################################################
# Map Function
# var=list(map(func,iterable))
# print(var)

# 1.
l=[1,2,3,4,5,6,7,8,9,10]
square_map=list(map(square_of,l))
# print(square_map)

square_map1=list(map(lambda num:num**2,l))
# print(square_map1)

2.
l1=[1,2,3,4,5,6,7,8,9,10]
def check_even(num):
    if num % 2==0:
        return num

# print(check_even(2))
# check_even_=(lambda num: num%2==0)

# print(tuple(map(check_even,l1)))

# 3.
companies=["Google","Meta","Microsoft","Apple","Samsung"]
def check_len(string):
    return len(string)>5
check_len_=(lambda string : len(string)>5)
#
# print(check_len("Google"))
# print(check_len_("Google"))
#
# print(list(map(check_len,companies)))

########################################################################
# Filter Function
# list(filter(func,iterable))
1.
def check_odd(num):
    return num % 2 == 1

# print(check_odd(2))

check_odd_=(lambda num : num % 2==1)
# print(check_odd_(11))

# print(list(filter(check_odd,range(1,11))))

# 2.
# companies=["Google","Meta","Microsoft","Apple","Samsung"]

def check_len(string):
    return len(string)>5

check_len_=(lambda string : len(string)>5)
#
# print(check_len("Google"))
# print(check_len_("Google"))

print(list(filter(check_len,companies)))

# companies.sort()
# print(companies)

#######################################################################

# Sorted Function
# var=sorted(iterable/collection,key=<sorting_condition>)
# 1.
companies=["Google","Meta","Microsoft","Apple","Samsung"]

sorted_companies=sorted(companies,key=len)
# print(sorted_companies)


# 2.
temperatures=[('Rajasthan',45),('Hyderabad',44),
              ('Bengaluru',27),('Delhi',35),('Mumbai',38),('Chennai',42)]

def sort_temp(item):
    return item[-1]
temperatures_sorted=sorted(temperatures,key=lambda item:item[-1])
# print(temperatures_sorted)

3.
temperatures={'Rajasthan':45,'Hyderabad':44,
              'Bengaluru':27,'Delhi':35,'Mumbai':38,'Chennai':42}

temp_sort=sorted(temperatures,key=lambda item:temperatures[item])
# print(temp_sort)

sort_temp=sorted(temperatures.items(),key=lambda item:item[-1])
# print(sort_temp)












