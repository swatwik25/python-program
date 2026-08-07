class Node:
    def __init__(self,el):
        self.data=el
        self.next=None
        self.prev=None
class DCL:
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
                temp.prev=ptr
                ptr = temp
            ch = input("Do you want to add another node (y/n): ")
        if self.head != None:
            ptr.next = self.head
            self.head.prev=ptr
    def dispforward(self):
        if self.head==None:
            print("Empty:")
            return
        print("forward direction:")
        ptr=self.head
        while True:
            print(ptr.data, "---->", end="")
            ptr=ptr.next
            if ptr==self.head:
                break
        print("(head)")
    def dispbackward(self):
        if self.head==None:
            print("Empty:")
            return
        print("Backward direction:")
        ptr=self.head.prev
        while True:
            print(ptr.data, "---->", end="")
            ptr=ptr.prev
            if ptr==self.head.prev:
                break
        print("(tail)")
    def intbeg(self,ele):
        

d=DCL()
d.create()
d.dispforward()
d.dispbackward()
d.intbeg(40)
d.dispforward()
d.dispbackward()


