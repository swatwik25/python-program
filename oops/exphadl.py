
'''class NegativeError(BaseException):
    def init(self):
        print("negative number not allow")
print("enter a number ")
no=int(input())
if no<0:
    raise NegativeError()
else:
    print("number=",no)
print("program end")'''



class bank():
	def __init__(self,name,bal,accno):
		self.__name=name
		self.__bal=bal
		self.__accno=accno
	def deposite(self,num):
		print("the deposited amt: ",num)
		if self.__bal+num> 50000:
			raise depositeerror()
		else:
			self.__bal=self.__bal+num
			print("Amt changed successfully :")
	def withdraw(self,n):
		print("the withdrawl amt: ",n)
		if self.__bal- n<5000:
			raise withdrawerror()
		else:
			self.__bal=self.__bal-n
			print("Amt withdraw successfully")
		
	def show(self):
		print("name: ",self.__name)
		print("balance: ",self.__bal)
		print("account number: ",self.__accno)
		print("___________________________________")


class depositeerror(Exception):
    def __init__(self):
        super().__init__("balance more than 50000 is not allowed")

class withdrawerror(Exception):
    def __init__(self):
        super().__init__("balance less than 5000 is not allowed")
b1=bank("ram",30000,132452)
try:
	b1.show()
	b1.withdraw(24000)
	b1.show()
	b1.withdraw(1003)
	b1.show()
	b1.deposite(30000)
	b1.show()
	b1.deposite(20000)
	b1.show()
except withdrawerror as e:
	print(e)
except depositeerror as e:
	print(e)

        
