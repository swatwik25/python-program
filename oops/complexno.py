class complex():
	def __init__(self,real,img):
		self.real=real
		self.img=img
	def disp(self):
		print("Complex Number  : ",self.real,"+",self.img,"i")
	def add(self,com,com1):
		self.real=com1.real+com.real
		self.img=com1.img+com.img

c1=complex(3,4)
c1.disp()
c2=complex(4,5)
c2.disp()
c3=complex(0,0)
c3.add(c1,c2)
print("after adding")
print("______________________________")
c3.disp()