class Node:
    def __init__(self,el):
        self.data=el
        self.next=None
class CLL:
    def __init__(self):
        self.head=None
    def create(self):
        ch="y"
        ptr=None
        while ch.lower() == "y":
            n=int(input("Enter the data: "))
            temp=Node(n)
            if self.head == None:
                self.head = temp
                ptr = temp
            else:
                ptr.next = temp
                ptr = temp
            ch = input("Do you want to add another node (y/n): ")
        if self.head != None:
            ptr.next = self.head
    def disp(self):
        if self.head==None:
            print("Empty:")
            return
        ptr=self.head
        while True:
            print(ptr.data, "---->", end="")
            ptr=ptr.next
            if ptr==self.head:
                break
        print("(back to head)")

    def delbeg(self):
        if self.head==None:
            print("empty:")
            return
        if self.head.next==self.head:
            print("delete data",self.head.data)
            self.head=None
            return
        prt=self.head
        while prt.next!=self.head:
            prt=prt.next
        temp=self.head
        self.head=self.head.next
        temp.next=None
        prt.next=self.head       

c=CLL()
c.create()
c.disp()
c.delbeg()
c.disp()