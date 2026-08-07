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
        e=self.arr[self.top]
        self.top=self.top-1
        return e

    def disp(self):
        if self.top==-1:
            print("no element")
            return
        i = self.top
        while i >=0:
            print(self.arr[i])
            i -= 1
class infixtoprefix:
    def operand(self,i):
        if ('a' <= i <= 'z') or ('A' <= i <= 'Z') or ('0' <= i <= '9'):
            return True
        return False
    def precidence(self,i):
        if i=='^':
            return 3
        elif i=='*'or i=='/':
                return 2
        else:
            return 1
    def operator(self,i):
        if i=='+'or i=='-'or i=='*'or i=='/'or i=='^' :
            #print("precidence",precident(i))
            return True
        return False
    def intopre(self,i,s):
        temp = ""
        for ch in i:
            if ch == "(":
                temp += ")"
            elif ch == ")":
                temp += "("
            else:
                temp += ch
        i = temp
        i=i[::-1]
        print(i)
        p=""
        i=i+")"
        s.push("(") 
        for ch in i:
            if self.operand(ch):
                p+=ch
            elif self.operator(ch):
                x=s.pop()
                while self.operator(x) and self.precidence(x)>self.precidence(ch):
                    p+=x
                    x=s.pop()
                s.push(x)
                s.push(ch)
            elif ch==")":
                y=s.pop()
                while y!="(":
                    p+=y
                    y=s.pop()
            elif ch=="(":
                s.push(ch)
        p=p[::-1]
        return p
s=mystack(50)
i=input("enter a infix expression: ")
a=infixtoprefix()
print(a.intopre(i,s)) 
