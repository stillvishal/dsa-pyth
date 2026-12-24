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
        self.isSubtree(root.left, subRoot)
        self.isSubtree(root.right, subRoot)
        