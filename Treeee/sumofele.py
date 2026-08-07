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
    def preorder(self,root):
        if root==None:
            return
        print(root.data)
        self.preorder(root.left)
        self.preorder(root.right)
    def inorder(self,root):
        if root==None:
            return
        self.inorder(root.left)
        print(root.data)
        self.inorder(root.right)

    def postorder(self,root):
        if root==None:
            return
        self.postorder(root.left)
        self.postorder(root.right)
        print(root.data)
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
    def addall(self,root):
            if root == None:
                return
            s=0
            queue = [root]
            while len(queue) > 0:
                temp = queue.pop(0)
                s=s+temp.data
                if temp.left != None:
                    queue.append(temp.left)
                if temp.right != None:
                    queue.append(temp.right)
            return s
    
t =Treee()
root=t.create()
#print("____pre____")
#t.preorder(root)
#print("____post____")
#t.postorder(root)
#print("____in____")
#t.inorder(root)
print("levdor")
t.levelorder(root)
s=t.addall(root)
print("sum of all ele: ", s)
    
