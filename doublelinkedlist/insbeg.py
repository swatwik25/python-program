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
    def insbeg(self, ele):
        temp = Node(ele)
        if self.head == None:
            self.head = temp
            return
        temp.next = self.head
        self.head.prev = temp
        self.head = temp
    def disp(self):
        if self.head == None:
            print("List is empty")
            return
        ptr = self.head
        while ptr != None:
            print(ptr.data,end="--->")
            ptr = ptr.next
        print("None")

d = DLL()
d.create()
print("\nOriginal List:")
d.disp()
d.insbeg(10)
d.insbeg(20)
print("\nAfter inserting at begining:")
print("____________________________________")
d.disp()