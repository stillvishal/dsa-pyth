# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isSubtree(self, root, subRoot):
        """
        :type root: Optional[TreeNode]
        :type subRoot: Optional[TreeNode]
        :rtype: bool
        """
        if root == None:
            return False
        if (root.val == subRoot.val) and (root.left.val == subRoot.left.val) and (root.right.val == subRoot.right.val):
            return True
        return self.isSubtree(root.left, subRoot)
        return self.isSubtree(root.right, subRoot)



class Solution(object):
    def isSubtree(self, root, subRoot):
        if not subRoot:
            return True
        if not root:
            return False

        # Check if the trees starting at this exact node are identical
        if self.isSameTree(root, subRoot):
            return True

        # Otherwise, keep searching in the left OR right subtree
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

    def isSameTree(self, p, q):
        # Both reached None at the same time -> identical
        if not p and not q:
            return True
        # One is None or values differ -> not identical
        if not p or not q or p.val != q.val:
            return False
        # Both left subtrees AND both right subtrees must match
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)