'''
def prime(n):
	s=0
	if n<4:
		 s=0
	else:
		for i in range (2,n//2):
			if n%i==0:
				s=s+1
			else:
				s=0
	return s==0
if prime(7):
	print("is prime")
else:
	print("not prime")

def prime(n):
	s=0
	if n<4:
		 s=0
	i=2
	while(i<n//2):
		if n%i==0:
			s=s+1
		else:
			s=0
		i=i+1
	return s==0
if prime(7):
	print("is prime")
else:
	print("not prime")
'''


s=0
def prime(n,i=2):
	global s
	if n<4:
		 s=0
	
	if(i<n//2):
		if n%i==0:
			s=s+1
		else:
			s=0
		prime(n,i+1)
		
	return s==0
if prime(7):
	print("is prime")
else:
	print("not prime")





