class Node:
	def __init__(self,el):
		self.data=el
		self.next=None
a=Node(10)
b=Node(20)
c=Node(30)
a.next=b
b.next=c
c.next=a
ptr=a
while True:
    print(ptr.data, "---->", end="")
    ptr=ptr.next
    if ptr==a:
        break
print("(back to head)")
