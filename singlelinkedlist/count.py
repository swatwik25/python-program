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
        print("null")
    def count(self):
        prt=None
        prt=self.head
        count=0
        while prt!=None:
            count+=1
            prt=prt.next
        print("number of element element of the list =",count)

s=SLL()
s.create()
s.disp()
s.count()


