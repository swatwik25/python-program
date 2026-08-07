'''
lambda parameter: expression


res=lambda x:x*x   #res function
print(res(5))


'''

#normal si
#____________


def si(p,r,t):
	s=(p*r*t)/100
	print(s)
p=int(input("Enter the principle amount: "))
r=int(input("Enter the rate of intrest: "))
t=int(input("Enter the time period: "))
si(p,r,t)


# lambda function 

si=lambda p,r,t:(p*r*t)/100
	
p=int(input("Enter the principle amount: "))
r=int(input("Enter the rate of intrest: "))
t=int(input("Enter the time period: "))
print(si(p,r,t))









