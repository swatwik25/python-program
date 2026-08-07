class mystack:
    def __init__(self,max):
        self.max=max
        self.arr=[0]*self.max
        self.top=-1
    def push(self,ele):
        if self.top==self.max-1:
            print("stack overflow")
            return
        self.top+=1
        self.arr[self.top]=ele
    def pop(self):
        if self.top ==-1:
            print("noelement")
            return
        print("delete element=",self.arr[self.top])
        self.top=self.top-1

    def disp(self):
        if self.top==-1:
            print("no element")
            return
        i = self.top
        while i >=0:
            print(self.arr[i])
            i -= 1

s=mystack(2)
s.push(5)
s.push(9)
s.push(1)
s.disp()
s.pop()