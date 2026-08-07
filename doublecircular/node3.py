class Node:
    def __init__(self,el):
        self.data=el
        self.next=None
        self.prev=None
a=Node(10)
b=Node(20)
c=Node(30)
a.next=b
a.prev=c
b.next=c
b.prev=a
c.next=a
c.prev=b

print("Backward direction:")
ptr=c
while True:
    print(ptr.data, "---->", end="")
    ptr=ptr.prev
    if ptr==c:
        break
print("(tail)")

print("forward direction:")
ptr=a
while True:
    print(ptr.data, "---->", end="")
    ptr=ptr.next
    if ptr==a:
        break
print("(head)")
