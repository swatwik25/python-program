class Node:
    def __init__(self, ele):
        self.data = ele
        self.next = None
        self.prev = None

class DLL:
    def __init__(self):
        self.head = None

    def create(self):
        ch = "y"

        while ch.lower() == "y":
            n = int(input("Enter the data: "))
            temp = Node(n)

            if self.head == None:
                self.head = temp
            else:
                ptr = self.head
                while ptr.next != None:
                    ptr = ptr.next
                ptr.next = temp
                temp.prev = ptr
            ch = input("Do you want to add another node (y/n): ")
    def delend(self):
        if self.head==None:
            print("empty")
            return
        if self.head.next==None:
            print("the deleted element",self.head.data)
            self.head=None
            return
        prt=self.head
        while prt.next.next!=None:
            prt=prt.next
        prt.next.prev=None
        prt.next=None
      
    def disp(self):
        if self.head == None:
            print("List is empty")
            return
        ptr = self.head
        while ptr != None:
            print(ptr.data,end="--->")
            ptr = ptr.next
        print("None")
d=DLL()
d.create()
d.disp()
d.delend()
d.disp()
