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
        if self.head==None:
            print("empty sll")
        ptr=self.head
        while ptr!=None:
            print(ptr.data,end="---->")
            ptr=ptr.next
        print()
    def delen(self):
        if self.head==None:
            print("empty sll")
            return
        if self.head.next==None:
            print("the deleted element",self.head.data)
            self.head=None
            return
        prt=self.head
        while prt.next.next!=None:
            prt=prt.next
        print("the deleted element",prt.next.data)
        prt.next=None
            


           
s=SLL()
s.create()
s.disp()
print("after delete at end")
s.delen()
s.delen()
s.disp()



