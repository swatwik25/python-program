class Node:
    def __init__(self,el):
        self.data=el
        self.next=None
class SLL:
    def create(self):
        ch="y"
        self.head=Node(10)
        prt=None
        cur=None
        prt=self.head
        while ch=="y":
            n=int(input("Enter the data:"))
            a=Node(n)
            cur=a
            prt.next=cur
            prt=cur
            ch=input("Enter (y) to continue::")
    def disp(self):
        ptr=self.head
        while ptr!=None:
            print(ptr.data,end="---->")
            ptr=ptr.next
        print()
    def sumel(self):
        prt=None
        prt=self.head
        sum=0
        while prt!=None:
            sum=prt.data+sum
            prt=prt.next
        print("sum of all element of the list =",sum)

s=SLL()
s.create()
s.disp()
s.sumel()


