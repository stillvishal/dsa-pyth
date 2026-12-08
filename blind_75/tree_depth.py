
def TreeDepth(root):
    if root == None:
        return 0
    lengthl = 1+TreeDepth(root.left)
    lengthr = 1 + TreeDepth(root.right)
    return max(lengthl,lengthr)
