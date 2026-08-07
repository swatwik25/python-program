class person():
	def __init__(self,name,age):
		self.__name=name
		self.__age=age
	def show(self):
		print("name of the person ",self.__name)
		print("age of the person ",self.__age)
	@property
	def name(self):
		return self.__name
	@name.setter
	def name(self,value):
		self.__name=value
	@property
	def age(self):
		return self.__age
	@age.setter
	def age(self,value):
		self.__age=value
class student(person):
	def __init__(self,name,age,roll,mark):
		self.__roll=roll
		self.__mark=mark
		super().__init__(name,age)
	def disp(self):
		print("roll no of the person ",self.__roll)
		print("mark of the person ",self.__mark)
	@property
	def roll(self):
		return self.__roll
	@roll.setter
	def roll(self,value):
		self.__roll=value
	@property
	def mark(self):
		return self.__mark
	@mark.setter
	def mark(self,value):
		self.__mark=value

s1=student("abhinav",18,31,88)
s1.show()
s1.disp()
s1.name="sreyansu"
print(s1.name)
















