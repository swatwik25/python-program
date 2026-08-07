'''
(1)no return value no argument   add two number 

def add():
	print("enter a number ")
	no1=int(input())
	print("enter another number ")
	no2=int(input())
	s=no1+no2
	print("sum=",s)
	return 
add()


(1)simpleinterset
(2)check even or odd
(3)f to c

'''

def si():
	p=int(input("Enter the principle amount: "))
	r=int(input("Enter the rate of intrest: "))
	t=int(input("Enter the time period: "))
	s=(p*r*t)/100
	print(s)
si()
    
def evod():
	n=int(input("Enter the number: "))
	if n%2==0:
		print(n," is even:")
	else :
		print(n," is odd: ")
evod()

def ftoc():
	fahrenheit = float(input("Enter temperature in Fahrenheit: "))
	celsius = (fahrenheit - 32) * 5 / 9
	print("Temperature in Celsius =", celsius)
ftoc()













