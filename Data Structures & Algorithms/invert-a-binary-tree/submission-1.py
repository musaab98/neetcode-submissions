# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # base case: is null
        if not root:
            return
        # recurse left
        self.invertTree(root.left)
        # recurse right
        self.invertTree(root.right)
        # post: invert at curr (kids have all been flipped)
        root.left, root.right = root.right, root.left
        return root