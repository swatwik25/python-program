
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class SLL:
    def create(self):
        ch="y"
        x=int(input("enter the first ele"))
        self.head=Node(x)
        prt=None
        cur=None
        prt=self.head
        while ch=="y":
            n=int(input("Enter the next ele :"))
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
    def addTwoNumbers(self,l1, l2):
        dummy = Node(0)
        temp = dummy
        carry = 0
        while l1 or l2:
            a = l1.data if l1 else 0
            b = l2.data if l2 else 0
            total = a + b + carry
            carry = total // 10
            temp.next = Node(total % 10)
            temp = temp.next
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next
        if carry:
            temp.next = Node(carry)
        return dummy.next
s = SLL()
s1 = SLL()
print("First List:") 
s.create() 
s.disp() 
print("Second List:") 
s1.create() 
s1.disp() 
result = s.addTwoNumbers(s.head, s1.head) 
print("Result:") 
ptr = result 
while ptr != None: 
    print(ptr.data, end="---->") 
    ptr = ptr.next



