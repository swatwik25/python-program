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
    def search(self, ele):
        ptr = self.head
        self.__count = 1
        while ptr != None:
            if ptr.data == ele:
                print("Element found at", self.__count, "position")
                return
            ptr = ptr.next
            self.__count += 1
        print("Element not found")
s=SLL()
s.create()
s.disp()
s.search(30)


