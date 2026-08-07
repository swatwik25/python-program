class Rectangle:
	def __init__(self,length,breadth):
		self.length=length
		self.breadth=breadth
	def perimeter(self):
		return 2*(self.length+self.breadth)
	def area(self):
		return self.length*self.breadth
	def show(self):
		print("----------------------------")
		print("| length of rectangle= ",self.length)
		print("| breadth of rectangle= ",self.breadth)
'''r1=Rectangle(5,10)
r1.show()
print("area of rectangle =",r1.area())
p=r1.perimeter()
print("perimeter of rectangle=",p)
r2=Rectangle(4,13)
r2.show()
print("area of rectangle =",r2.area())
p=r2.perimeter()
print("perimeter of rectangle=",p)
r3=Rectangle(2,6)
r3.show()
print("area of rectangle =",r3.area())
p=r3.perimeter()
print("perimeter of rectangle=",p)
'''
R=[Rectangle(3,7),Rectangle(5,6),Rectangle(2,4)]
for i in R:
	i.show()

	print("| area= ",i.area())
	print("| perimeter= ",i.perimeter())
	print("----------------------------")