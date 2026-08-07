'''class time:
	def __init__(self,hour,mint,sec):
		self.__hour=hour
		self.__mint=mint
		self.__sec=sec
	def disp(self):
		print(self.__hour, ":", self.__mint, ":", self.__sec)
	def add(self, t1, t2):
		self.__sec = t1.__sec + t2.__sec
		self.__mint = t1.__mint + t2.__mint
		self.__hour = t1.__hour + t2.__hour
		if self.__sec >= 60:
			self.__sec =self.__sec -60
			self.__mint =self.__mint+ 1
		if self.__mint >= 60:
			self.__mint =self.__mint -60
			self.__hour =self.__hour+ 1
t1=time(3,45,57)
t1.disp()
t2=time(4,55,34)
t2.disp()
t3=time(0,0,0)
t3.add(t1,t2)
print("after adding")
print("__________________________")
t3.disp()'''


class time:
	def __init__(self,day,hour,mint,sec):
		self.__day=day
		self.__hour=hour
		self.__mint=mint
		self.__sec=sec
	def __str__(self):
		return f"{self.__day} : {self.__hour} : {self.__mint} : {self.__sec}"
	def __add__(self, t1):
		t3=time(0,0,0,0)
		t3.__sec = t1.__sec + self.__sec
		t3.__mint = t1.__mint +self.__mint
		t3.__hour = t1.__hour + self.__hour
		t3.__day = t1.__day + self.__day

		if t3.__sec >= 60:
			t3.__sec =t3.__sec -60
			t3.__mint =t3.__mint+ 1
		if t3.__mint >= 60:
			t3.__mint =t3.__mint -60
			t3.__hour =t3.__hour+ 1
		if t3.__hour >= 24:
			t3.__hour =t3.__hour -24
			t3.__day=t3.__day+ 1
		return t3
t1=time(1,13,45,57)
print(t1)
print(t1.__str__())
'''
t1.disp()
t2=time(2,14,55,34)
t2.disp()
t3=t1+t2
print("after adding")
print("__________________________")
t3.disp()'''



