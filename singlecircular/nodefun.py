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
        print("(back to head)",self.head)
c=CLL()
c.create()
c.disp()