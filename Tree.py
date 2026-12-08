from blind_75.tree_depth import TreeDepth
#Binary Tree Traversals

#Pre Order Traversal

class Node:
    def __init__(self, value):
        self.left = None
        self.right = None
        self.data = value

def preOrder(root):
    if (root != None):
        print(root.data, end = " ")
        preOrder(root.left)
        preOrder(root.right)
    

def inorder(root):
    if (root != None):
        inorder(root.left)
        print(root.data, end = " ")
        inorder(root.right)
    
def postOrder(root):
    if (root != None):
        postOrder(root.left)
        postOrder(root.right)
        print(root.data, end = " ")
    

# root = Node(1)
# root.left = Node(3)
# root.right = Node(5)
# root.left.left = Node(2)
# root.left.right = Node(4)
# root.right.right = Node(8)

# preOrder(root)
# print("\n")
# inOrder(root)
# print("\n")
# postOrder(root)
# print("\n")

# #testing

# class test:
#     def __init__(self):
#         pass
#     def sum(a):
#         print(a+8)

# test.sum(7)
# q1 = test()
# q1.sum(7)

#Binary Search Tree


def insert(root, value):
    if (root == None):
        return Node(value)
    if (root.data == value):
        return root
    if (root.data < value):
        root.right = insert(root.right, value)
    if (root.data > value):
        root.left = insert(root.left, value)
    return root

def search(root, value):
    if (root == None):
        print("Element not found", end = "\n")
        return
    if (root.data == value):
        print("Element is found", end = "\n")
        return 
    if (root.data < value):
        search(root.right, value)
    if (root.data > value):
        search(root.left, value)
    return root


def getSucc(root):
    root = root.right
    while (root != None and root.left != None):
        
        root = root.left
    return root


        
def delete(root, value):
    if (root == None):
        print("Element not found", end = "\n")
        return root  #new trees root node
    if (root.data > value):
        root.left = delete(root.left, value)
    elif (root.data < value):
        root.right = delete(root.right, value)
    
        
    
    else:
        if (root.left == None):
            return root.right
        if (root.right == None):
            return root.left
        #for if two child nodes
        else:
            succ = getSucc(root)
            root.data = succ.data
            root.right = delete(root.right, succ.data)

    
    return root



root = insert(None, 20)
root = insert(root, 15)
root = insert(root, 30)

root = insert(root, 12)
root = insert(root, 18)

inorder(root)
a = TreeDepth(root)
print(a)