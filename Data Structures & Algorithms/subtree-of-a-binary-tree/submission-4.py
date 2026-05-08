# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # null node
        if not root:
            return False if subRoot else True
        # recurse subtree if found, return true if exact match
        if root.val == subRoot.val:
            if self.subrecurse(root, subRoot):
                return True
        # if not found, keep traversing tree regularly
        l = self.isSubtree(root.left, subRoot)
        r = self.isSubtree(root.right, subRoot)
        # subRoot not found at all, return False
        return l or r

    def subrecurse(self, root, sub):
        # no sub
        if not sub:
            return True if not root else False
        # no root
        if not root:
            return False
        # different values
        if sub.val != root.val:
            return False
        # recurse left and right
        l = self.subrecurse(root.left, sub.left)
        r = self.subrecurse(root.right, sub.right)
        # true only when exact match on both sides
        return l and r









    