# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        pair = [0, None]
        inOrder(root, pair, k)
        return pair[1]

def inOrder(root, pair, k):
    if not root or pair[0] >= k:
        return
    inOrder(root.left, pair, k)
    pair[0] += 1
    if pair[0] == k:
        pair[1] = root.val
    inOrder(root.right, pair, k)



