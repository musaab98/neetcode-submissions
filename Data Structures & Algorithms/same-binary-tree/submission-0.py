# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # case 1: neither exists
        if not p and not q:
            return True
        # case 2: one root exists, other doesn't
        if not p or not q:
            return False
        # case 3: both exist, different value
        if p.val != q.val:
            return False
        # recurse: both exist and same value
        l = self.isSameTree(p.left, q.left)
        r = self.isSameTree(p.right, q.right)
        return l and r