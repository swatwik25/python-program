class Node:
	def __init__(self,el):
		self.data=el
		self.next=None
a=Node(10)
b=Node(20)
c=Node(30)
a.next=b
b.next=c
prt=a
while prt!=None:
	print(prt.data,"---->",end="")
	prt=prt.next