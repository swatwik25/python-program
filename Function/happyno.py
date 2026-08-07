def is_happy(n):
    while n != 1 and n != 4:
        s = 0
        while n > 0:
            digit = n % 10
            s += digit ** 2
            n //= 10
        n = s
    return n == 1

num = int(input("Enter a number: "))

if is_happy(num):
    print(num, "is a Happy Number")
else:
    print(num, "is not a Happy Number")



    