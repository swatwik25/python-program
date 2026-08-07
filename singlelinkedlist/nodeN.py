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

