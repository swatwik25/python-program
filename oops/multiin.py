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
class engineeringstud(student):
	def __init__(self,name,age,roll,mark,branch):
		self.__branch=branch
		super().__init__(name,age,roll,mark)
	def look(self):
		print("the branch of the preson:",self.__branch)
	@property
	def branch(self):
		return self.__branch
	@branch.setter
	def branch(self,value):
		self.__branch=value


s1=engineeringstud("abhinav",18,31,88,"datascience")
print("_____________________________")
s1.show()
s1.disp()
s1.look()
print("_____________________________")
s1.name="sreyansu"
s1.branch="AIML"
s1.show()
s1.disp()
s1.look()
print("_____________________________")















