a = int(input("Enter a number:   "))
b = int(input("Enter another number:   "))
print(a/b)

def isOdd(num):
    if num % 2 == 0:
        return True
    else:
        return False
print("the given number is odd") if isOdd(a) else print("the given number is even")

