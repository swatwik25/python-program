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
    def inend(self,ele):
            temp=Node(ele)
            if self.head==None:
                self.head=temp
                return
            ptr=self.head
            while ptr.next!=None:
                ptr=ptr.next
            ptr.next=temp
            

s=SLL()
s.create()
s.disp()
s.inend(50)
s.inend(60)
s.disp()



