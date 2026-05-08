# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        out = []
        inOrder(root, out)
        curr = out[0]
        for i in range(1, len(out)):
            if out[i] <= out[i-1]:
                return False
        return True

def inOrder(root, out):
    if not root:
        return
    inOrder(root.left, out)
    out.append(root.val)
    inOrder(root.right, out)



