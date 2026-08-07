def si(p,r,t):
	s=(p*r*t)/100
	return s
p=int(input("Enter the principle amount: "))
r=int(input("Enter the rate of intrest: "))
t=int(input("Enter the time period: "))
si= si(p,r,t)
print("simple intrest",si)



def evod(n):
	if n%2==0:
		return True
	else :
		return False
n=int(input("Enter the number: "))
if(evod(n)):
	print("even")
else:
	print("odd")



def ftoc(f):
	c = (f - 32) * 5 / 9
	return c
f = float(input("Enter temperature in Fahrenheit: "))
r=ftoc(f)
print("Temperature in Celsius =", r)