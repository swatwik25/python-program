class Node:
    def __init__(self,ele):
        self.left=None
        self.right=None
        self.data=ele
class Treee:
    def __init__(self):
        self.root=None
    def create(self):
        n = int(input("Enter data (-1 for no node): "))
        if n == -1:
            return None
        root = Node(n)
        print("Enter left child of", n)
        root.left = self.create()
        print("Enter right child of", n)
        root.right = self.create()
        return root
    def preorder(self, root):
        if root == None:
            return
        stack = [root]
        while stack:
            temp = stack.pop()
            print(temp.data)
            if temp.right != None:
                stack.append(temp.right)
            if temp.left != None:
                stack.append(temp.left)
    def inorder(self, root):
        stack = []
        current = root
        while current != None or len(stack) > 0:
            while current != None:
                stack.append(current)
                current = current.left
            current = stack.pop()
            print(current.data)
            current = current.right
    def postorder(self, root):
        if root == None:
            return
        stack1 = [root]
        stack2 = []
        while stack1:
            temp = stack1.pop()
            stack2.append(temp)
            if temp.left != None:
                stack1.append(temp.left)
            if temp.right != None:
                stack1.append(temp.right)
        while stack2:
            temp = stack2.pop()
            print(temp.data)
    def levelorder(self,root):
        if root == None:
            return
        queue = [root]
        while len(queue) > 0:
            temp = queue.pop(0)
            print(temp.data)
            if temp.left != None:
                queue.append(temp.left)
            if temp.right != None:
                queue.append(temp.right)
t=Treee()
root=t.create()
print("____pre____")
t.preorder(root)
print("____post____")
t.postorder(root)
print("____in____")
t.inorder(root)
print("levdor")
t.levelorder(root)
    
