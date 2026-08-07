class node:
    def __init__(self):
        self.data = 0
        self.next=None
class mystack():
    top=None
    def push(self,ele):
        cur=node()
        cur.data=ele
        cur.next=mystack.top
        mystack.top=cur
    def pop(self):
        if mystack.top==None:
            print("stack empty")
            print("data deleted",mystack.top.data)
            mystack.top=mystack.top.next
    def disp(self):
        if mystack.top is None:
            print("Stack empty")
            return
        temp = mystack.top
        while temp is not None:
            print(temp.data)
            temp = temp.next
s = mystack()
s.push(10)
s.push(20)
s.push(30)
s.disp()
print("-----")  
s.pop()   
print("-----")
s.disp()
print("-----")                                                                                                                                                                                                                                                                                                                                                                                                                                                                 