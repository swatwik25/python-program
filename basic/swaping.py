n=int(input("enter a five digit number: "))
a=n%10         #5
n=n//10
b=n%10          #4
n=n//10
c=n%10          #3
n=n//10
d=n%10          #2
n=n//10
e=n%10         #1

n=e*10000+b*1000+c*100+d*10+a
print(n)


