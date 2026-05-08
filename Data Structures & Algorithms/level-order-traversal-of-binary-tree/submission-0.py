# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        q = [root]
        out = [[root.val]]
        while q:
            size = len(q)
            lvl = []
            for i in range(size):
                if q[0].left:
                    lvl.append(q[0].left.val)
                    q.append(q[0].left)
                if q[0].right:
                    lvl.append(q[0].right.val)
                    q.append(q[0].right)
                q.pop(0)
            if lvl:
               out.append(lvl)
        return out









