class Node:
    def __init__(self,ele):
        self.left=None
        self.right=None
        self.data=ele
def preorder(root):
    if root==None:
        return
    print(root.data)
    preorder(root.left)
    preorder(root.right)
def inorder(root):
    if root==None:
        return
    inorder(root.left)
    print(root.data)
    inorder(root.right)

def postorder(root):
    if root==None:
        return
    postorder(root.left)
    postorder(root.right)
    print(root.data)
def levelorder(root):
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
root=Node(10)
root.left=Node(20)
root.right=Node(30)
root.left.left=Node(40)
root.left.right=Node(50)
print("____pre____")
preorder(root)
print("____post____")
postorder(root)
print("____in____")
inorder(root)
print("levdor")
levelorder(root)
    
