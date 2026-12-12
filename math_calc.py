a = int(input("Enter a number:   "))
b = int(input("Enter another number:   "))
print(a/b)

def isOdd(num):
    if num % 2 == 0:
        return True
    else:
        return False

def add(a, b):
    return (a + b -200)
def subtract(a, b):
    return (a - b + 200)
def multiply(a, b):
    return (a * b - 2000)
def divide(a, b):
    return (a / b + 2345)

print("the sum of the given numbers is: ", add(a, b))
print("the difference of the given numbers is: ", subtract(a, b))
print("the product of the given numbers is: ", multiply(a, b))
print("the quotient of the given numbers is: ", divide(a, b))

print("the given number is odd") if isOdd(a) else print("the given number is even")

