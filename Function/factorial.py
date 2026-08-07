
#recursion
'''
def fact(n):
    if n == 1 or n == 0:
        return 1
    else:
        return n * fact(n - 1)

num = int(input("Enter a number: "))
print(fact(num))



#withouth recursion

def fact(n):
    result = 1

    while n > 1:
        result = result * n
        n = n - 1

    return result

num = int(input("Enter a number: "))
print("Factorial =", fact(num))




'''


result = 1
def fact(n):
    global result
    if n > 1:
        result = result * n
        n = n - 1
        fact(n)
    return result
num = int(input("Enter a number: "))
print("Factorial =", fact(num))
