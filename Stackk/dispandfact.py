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
        if self.top == -1:
            print("noelement")
            return None
        ele = self.arr[self.top]
        print("delete element =", ele)
        self.top -= 1
        return ele

    def disp(self):
        if self.top==-1:
            print("no element")
            return
        i = self.top
        while i >=0:
            print(self.arr[i])
            i -= 1
def factorial(s):
    if s.top == -1:      
        return 1
    x = s.pop()          
    return x * factorial(s)
s=mystack(10)

for i in range(1,11):
    s.push(i)
print("Stack Elements:")
s.disp()
fact=factorial(s)
print("Factorial =",fact)