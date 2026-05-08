# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        return find(root, p, q, [False, False])
        

def find(root, p, q, pair):
    if not root:
        return None
    print("ROOT:", root.val, "TARGETS:", p.val, q.val, "PAIR:", pair)
    # recurse (post order)
    l = find(root.left, p, q, pair)
    if l:
        print("returning L", l)
        return l
    x = False
    if pair[0] or pair[1]:
        x = True
    r = find(root.right, p, q, pair)
    if r and not x:
        print("returning R", r)
        return r
    if pair[0] and pair[1]:
        return root
    # post
    print("POST RECURSE", root.val, l, r, pair)
    if root.val == p.val:
        pair[0] = True
        print("UPDATED P:", pair)
    if root.val == q.val:
        pair[1] = True
        print("UPDATED Q:", pair)
    # print("BBBBBBB", root.val, l, r)
    if pair[0] and pair[1]:
        if l and not r:
            print("RETURNED", l.val)
            return l
        elif r and not l:
            print("RETURNED", r.val)
            return r
        print("RETURNED", root.val)
        return root
    return None










