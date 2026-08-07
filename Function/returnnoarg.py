
def si():
	p=int(input("Enter the principle amount: "))
	r=int(input("Enter the rate of intrest: "))
	t=int(input("Enter the time period: "))
	s=(p*r*t)/100
	return s
print("simple intrest+=",si())
   



def evod():
	n=int(input("Enter the number: "))
	if n%2==0:
		return True
	else :
		return False
if(evod()):
	print("even")
else:
	print("odd")




def ftoc():
	fahrenheit = float(input("Enter temperature in Fahrenheit: "))
	celsius = (fahrenheit - 32) * 5 / 9
	return celsius
c=ftoc()
print("temp in celsius: ",c)