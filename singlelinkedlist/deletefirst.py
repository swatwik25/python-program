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
    """def delete(self, ele):
        ptr=self.head
        prev=None
        while ptr!=None:
            if ptr.data==ele:
                if prev==None:  
                    self.head=ptr.next
                else:                 
                    prev.next = ptr.next
                print("Element deleted.")
                return
            prev=ptr
            ptr=ptr.next
        print("Element not found. Deletion not possible.")"""
    def delete(self,ele):
        if(self.head==None):
            print("no element ")
            return
        if self.head.data==ele:
            self.head=self.head.next
            return
        ptr=self.head
       
        while ptr.next!=None:
           

            if ptr.data==ele:
                break
            prev=ptr
            ptr=ptr.next

        if ptr.next==None:
            print("delete elemnt no avaliable")
        else:
            prev.next=ptr.next
    def disp(self):
        ptr=self.head
        while ptr!=None:
            print(ptr.data,end="---->")
            ptr=ptr.next
        print("null")
s=SLL()
s.create()
s.disp()
s.delete(20)
s.disp()