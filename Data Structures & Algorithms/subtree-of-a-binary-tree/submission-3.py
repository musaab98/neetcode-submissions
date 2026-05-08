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
        # recurse subtree if found
        found = False
        if root.val == subRoot.val:
            # print("FOUND")
            found = self.subrecurse(root, subRoot)
        # if not found, keep traversing tree regularly
        l = self.isSubtree(root.left, subRoot)
        r = self.isSubtree(root.right, subRoot)
        # subRoot not found at all, return False
        # print("OUT:", l, r)
        return l or r or found

    def subrecurse(self, root, sub):
        # no sub
        if not sub:
            # print("NO SUB:", True if not root else False)
            return True if not root else False
        # no root
        if not root:
            # print("MISMATCH")
            return False
        # different values
        if sub.val != root.val:
            # print("MISMATCH")
            return False
        print(root.val, sub.val)
        l = self.subrecurse(root.left, sub.left)
        r = self.subrecurse(root.right, sub.right)
        # print(f"{sub.val}-{root.val}, {l}-{r}")
        return l and r









    