# yield


def sample():
    print("First Line")
    a=100
    yield a
    print("Second Line")

# s=sample()
# print(next(s))
# print(next(s))


def Countdown(n):
    print("Starting Countdown")
    while n > 0:
        yield n
        print("Starting again")
        n=n-1
    print("It's about to blast")

# countdown=Countdown(10)
# print(next(countdown))
# print(next(countdown))
# print(next(countdown))
# print(next(countdown))
# print(next(countdown))
# print(next(countdown))
# print(next(countdown))
# print(next(countdown))
# print(next(countdown))

# Another way of executing generator
# for _ in range(11):
#     print(next(countdown))

def fibonacci():
    a=0
    b=1
    print(a)
    print(b)
    while True:
        res=a+b
        yield res
        a=b
        b=res

fib=fibonacci()

l=[]
for _ in range(11):
    l.append(next(fib))

print(l)











