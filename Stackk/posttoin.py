class mystack:
    def __init__(self, max):
        self.max = max
        self.arr = [0] * self.max
        self.top = -1
    def push(self, ele):
        if self.top == self.max - 1:
            print("Stack Overflow")
            return
        self.top += 1
        self.arr[self.top] = ele
    def pop(self):
        if self.top == -1:
            print("Stack Underflow")
            return
        ele = self.arr[self.top]
        self.top -= 1
        return ele
class PostfixToInfix:
    def operand(self, ch):
        if ('a' <= ch <= 'z') or ('A' <= ch <= 'Z') or ('0' <= ch <= '9'):
            return True
        return False
    def operator(self, ch):
        if ch in "+-*/^":
            return True
        return False
    def posttoinfix(self, exp, s):
        
        for ch in exp:
            if self.operand(ch):
                s.push(ch)
            elif self.operator(ch):
                op2 = s.pop()
                op1 = s.pop()
                temp = "(" + op1 + ch + op2 + ")"
                s.push(temp)
        return s.pop()
s = mystack(50)
exp = input("Enter Postfix Expression: ")
obj = PostfixToInfix()
ans = obj.posttoinfix(exp, s)z 
print("Infix Expression:", ans)