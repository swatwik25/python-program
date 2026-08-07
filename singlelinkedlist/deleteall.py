class Node:
    def __init__(self,el):
        self.data=el
        self.next=None
class SLL:
    def create(self):
        ch="y"
        n=int(input("Enter the first number:"))
        self.head=Node(n)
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
    def delete(self):
        if(self.head==None):
            print("no element ")
            return
        ptr=self.head
        ptr1=None
        while ptr.next!=None: 
            p=ptr
            ptr1=ptr.next
            while ptr1!=None:
                if ptr.data==ptr1.data:
                    p.next=ptr1.next
                    ptr1=p.next
                else:
                    p=ptr1
                    ptr1=ptr1.next
            ptr=ptr.next
            if ptr==None:
                break
    def disp(self):
        ptr=self.head
        while ptr!=None:
            print(ptr.data,end="---->")
            ptr=ptr.next
        print("null")
s=SLL()
s.create()
s.disp()
s.delete()
s.disp()