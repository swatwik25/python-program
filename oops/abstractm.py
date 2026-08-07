from abc import ABC, abstractmethod
class Shape(ABC):
	@abstractmethod
	def area(self):
		pass
	@abstractmethod
	def perimeter(self):
		pass
class rectangle(Shape):
	def __init__(self,a,b):
		self.__a=a
		self.__b=b
	def area(self):
		print("area of the rectangle :",self.__a*self.__b)
	def perimeter(self):
		print("perimeter of the rectangle :",2*(self.__a+self.__b))
class square(Shape):
	def __init__(self,x):
		self.__x=x
	def area(self):
		print("area of the square :",(self.__x*self.__x))
	def perimeter(self):
		print("perimeter of the square :",(4*self.__x))
s1=rectangle(5,6)
s1.area()
s1.perimeter()
s2=square(6)
s2.area()
s2.perimeter()
