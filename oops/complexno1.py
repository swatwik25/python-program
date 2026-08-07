class complex :
	def __init__(self,real,img):
		self.real=real
		self.img=img
	def disp(self):
		print("Complex Number  : ",self.real,"+",self.img,"i")
	def __add__(self,com):
		c3=complex(0,0)
		c3.real=self.real+com.real
		c3.img=self.img+com.img
		return c3

c1=complex(3,4)
c1.disp()
c2=complex(4,5)
c2.disp()
c3=c1+c2  #c1.__Add__(c2)

print("after adding")
print("______________________________")
c3.disp()