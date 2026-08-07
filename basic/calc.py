a=int(input("Enter a number:"))
b=int(input("Enter the second number:"))
print("choice: ")
print("1: addition")
print("2: subtraction")
print("3: multiplication")
print("4: division")
n=int(input("Enter your choice:"))

if(n==1):
	print("add: ",a+b)
elif(n==2):
	print("sub: ",a-b)
elif(n==3):
	print("mult: ",a*b)
elif(n==4):
	if(b==0):
		print("zero division error")
	else:
		print("div: ",a/b)
else:
	print("Invalid choice")