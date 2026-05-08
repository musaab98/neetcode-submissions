# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count = [1]
        threshold = root.val
        find(root.left, threshold, count)
        find(root.right, threshold, count)
        return count[0]

def find(root, threshold, count):
    # null node
    if not root:
        return
    # node is good
    if root.val >= threshold:
        threshold = root.val
        count[0] += 1
    find(root.left, threshold, count)
    find(root.right, threshold, count)
    return
    








