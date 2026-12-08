# Conditional Statements
# 1. Simple If
# 2. If-Else
# 3. Elif
# 4. Nested If

# Simple If

# if <condition>:
#     Statement Block


# age=int(input("Enter Your Age"))
#
# if age >= 18 :                       # if False:
#     print("You are eligible to vote")


# available_fruits=['grapes','apple','orange','mango']
#
# fruit_needed=input("Enter the fruit you need")
#
# if fruit_needed in available_fruits:
#     print(f"We can deliver the {fruit_needed} you've asked")

##########################################################

# If-Else

# age=int(input("Enter Your Age"))
#
# if age >= 18:                       # if False:
#     print("You are eligible to vote")
# if age >= 70:
#     print("You are eligible for in-house voting")
# else:
#     print("You are not eligible for voting")

# available_fruits=['grapes','apple','orange','mango']
#
# fruit_needed=input("Enter the fruit you need")
#
# if fruit_needed.lower() in available_fruits:
#     print(f"We can deliver the {fruit_needed.lower()} you've asked")
# else:
#     print(f"Sorry the fruit {fruit_needed} that you've asked for is not available")

##########################################################

# Elif Statement

# age=int(input("Enter Your Age"))
#
# if 18 <= age < 70:                       # if False:
#     print("You are eligible to vote")
# elif 70 <= age < 100:
#     print("You are eligible for in-house voting")
# else:
#     print("You are not eligible for voting")

# available_fruits=['grapes','apple','orange','mango']
#
# fruit_needed=input("Enter the fruit you need")
#
# if fruit_needed.lower() in available_fruits:
#     print(f"We can deliver the {fruit_needed.lower()} you've asked")
# elif fruit_needed not in available_fruits:
#     print(f"As of now the fruit {fruit_needed} is not available but i can get it for you")


# if <condition>:
#     if <condition>:
#         statement Block










