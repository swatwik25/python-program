num=int(input("enter a number:"))
if (num>9 and num<100 or num<-9 and num>-100):
	if((num//10)<10):
	   print("the numberis two digit number:")
else:
	print("not two digit number:")