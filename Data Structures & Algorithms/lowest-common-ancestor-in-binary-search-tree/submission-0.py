# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        out = root
        # recurse right
        if self.find(root.right, p) and self.find(root.right, q):
            out = self.lowestCommonAncestor(root.right, p, q)
        # recurse left
        elif self.find(root.left, p) and self.find(root.left, q):
            out = self.lowestCommonAncestor(root.left, p, q)
        return out
        

    def find(self, root, target):
        if not root:
            return False
        # base
        if root.val == target.val:
            return True
        # recurse
        return self.find(root.left, target) or self.find(root.right, target)










