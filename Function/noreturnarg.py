'''

(2)no return value with argument   add two number 

def add(no1,no2):
	s=no1+no2
	print("sum=",s)
	return
print("enter a number ")
no1=int(input())
print("enter another number ")
no2=int(input())
add(no1,no2)

(1)simpleinterset
(2)check even or odd
'''

def si(p,r,t):
	s=(p*r*t)/100
	print(s)
p=int(input("Enter the principle amount: "))
r=int(input("Enter the rate of intrest: "))
t=int(input("Enter the time period: "))
si(p,r,t)



def evod(n):
	if n%2==0:
		print(n," is even:")
	else :
		print(n," is odd: ")
n=int(input("Enter the number: "))
evod(n)



def ftoc(f):
	celsius = (f - 32) * 5 / 9
	print("Temperature in Celsius =", celsius)
f = float(input("Enter temperature in Fahrenheit: "))
ftoc(f)















