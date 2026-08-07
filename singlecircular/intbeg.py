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
        ptr=self.head
        while True:
            print(ptr.data, "---->", end="")
            ptr=ptr.next
            if ptr==self.head:
                break
        print("(back to head)")

    def intbeg(self,ele):
        temp=Node(ele)
        if self.head==None:
            self.head=temp
            self.head.next=self.head
            return
        prt=self.head
        while prt.next!=self.head:
            prt=prt.next
        prt.next=temp
        temp.next=self.head
        self.head=temp

c=CLL()
c.create()
c.disp()
c.intbeg(40)
#c.intbeg(50)
c.disp()