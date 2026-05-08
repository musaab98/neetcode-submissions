# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        balanced = [True]
        self.depth(root, balanced)
        return balanced[0]

    def depth(self, root: Optional[TreeNode], balanced: bool) -> int:
        # case 0: root is null -> balanced
        if not root or not balanced[0]:
            return 0
        l = 1 + self.depth(root.left, balanced)
        r = 1 + self.depth(root.right, balanced)
        if l - r >= 2 or r - l >= 2:
            balanced[0] = False
            print("NOT BALANCED")
        print(f"{root.val}: {l}-{r}")
        return max(l, r)







