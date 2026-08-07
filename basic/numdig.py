'''
n=int(input("Eneter the number:"))
if(n<10 and n>-10):
	print("    one digit number    ")
elif(n>9 and n<100 or n<-9 and n>-100):
	print("    two digit number    ")
elif(n>99 and n<1000 or n<-99 and n>-1000):
	print("    three digit number  ")
else:
	print("    other digit number  ")
'''

n=int(input("Eneter the number:"))


if(n<0):
	n=-n
if(n<10):	
	print("    one digit number    ")
elif(n<100):
	print("    two digit number    ")
elif(n<1000):
	print("    three digit number    ")
else:
	print("    other digit number    ")










