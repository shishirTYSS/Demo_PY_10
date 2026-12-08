# Looping Statements
# 1. While Loop
# 2. For Loop


# intilialize
# while condition
# Perform Operation
# updation


# i=1
# while i<=10:    # While True: (Starts the Loop)          While False: (Ends the Loop)
#     print("python")
#     i+=1

# i=1
# sum=0
# while i<=10:
#     sum=sum+i
#     i+=1
#
# print(sum)

# i=1
# prod=1
# while i<=5:
#     prod=prod*i
#     i+=1
#
# print(prod)


# s="Python has Strings"
# output=[]
# dictionary={}
# i=0
# while i<len(s):
#     output.append(s[i])
#     dictionary[s[i]]=i
#     i+=1

# print(output)
# print(dictionary)


# i=0
# while i<=100:
#     if i%2==0:
#         print(f"The number {i} is even")
#     elif i%2==1:
#         print(f'The number {i} is odd')
#     i+=1


# while True:
#     num=int(input("Enter the number"))
#     if num == 10:
#         print("The number you've guessed is correct")
#         # break
#     else:
#         print("Try some other method")


# For Loop

# for var in Collection/Datatype:
#     Statement Block

# s="Python has Strings"
# print(s[::-1])

# for char in s:
#     print(char)

s="Python has Strings as datatypes"
out=''
for char in s:
    out = char + out          # out = out + char

# print(out)

# 1.out = 'P' + '' = 'P'
# 2.out = 'y' + 'P' = 'yP'
# 3.out = 't' + 'yP' = 'tyP'
# 4.out = 'h' + 'tyP' = 'htyP'
# 5.out = 'o' + 'htyp' = 'ohtyP'
# 6.out = 'n' + 'othyP' = 'nothyP'
# 7.out = ' ' + 'nothyP' = ' nothyP'
# 8.out = 'h' + ' nothyP' = 'h nothyP'

li=s.split()

# for element in li:
#     print(element)


dictionary={'names':['akarsh','nishal','chandan','rickshi','sneha'],
            'location':('Kerala','Hassan','Chitradurga','Trichy','Hassan'),
            'id':[234,567,890,123,678]
            }

# print(dictionary.items())

# for item in dictionary.items():
#     print(item)

dictionary={'names':['akarsh','nishal','chandan','rickshi','sneha'],
            'location':('Kerala','Hassan','Chitradurga','Trichy','Hassan'),
            'id':[234,567,890,123,678]
            }

# for key in dictionary:
#     print(key,dictionary[key])   # Variable_name[key]


# print(dictionary.items())

# for item in dictionary.items():
#     print(item)


# print((list(range(-2,11,5))))

# for num in range(0,11,5):
#     print(num)

# for num in range(0,15):
#     print(num)


# for num in range(15,0,-1):
#     print(num)

# s="Python has Strings as datatype"
# out=''
# for char in range(len(s)-1,-1,-1):
#     out+=s[char]
#
# print(out)

# Pass Statement

# num=100
#
# if num > 50:
#     pass
# elif num < 10:
#     print("It's a small number")

# Continue Statement

# for num in range(0,101):
#     if num % 2 == 1:
#         continue
#     else:
#         print(num)


# Break Statement
# for num in range(0,101):
#     if num % 2 == 1:
#         break
#     else:
#         print(num)
# print('Hai')

# print(type(range(0,10)))

# for i in range(0,6):
#     print(i)
#     for j in range(0,11):
#         print(j)


# for i in range(0,6):
#     print(i)
#     for j in range(0,11):
#         print(j)
#     for k in range(0,6):
#         print(k)
#         for l in range(0,11):
#             print(l)
#             break
#         for m in range(0,6):
#             print("breaking loop")
#             for n in range(0,6):
#                 print(m,n)
# for o in range(0,11):
#     pass





