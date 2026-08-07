class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class SLL:
    def __init__(self):
        self.head = None
    def create(self):
        ch = "y" 
        while ch == "y":
            val = int(input("Enter data: ")) 
            newnode = ListNode(val) 
            if self.head == None: 
                self.head = newnode 
                temp = self.head 
            else: 
                temp.next = newnode 
                temp = newnode
            ch = input("Enter y to continue: ")
    def display(self):
        temp = self.head
        while temp != None:
            print(temp.val, end=" -> ")
            temp = temp.next
        print("None")
        

s = SLL()
s.create()
s.display()