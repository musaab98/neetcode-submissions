# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        nodes = {head}      # set of nodes
        curr = head
        curr = curr.next
        while curr:
            if curr.next in nodes:
                return True
            nodes.add(curr)
            curr = curr.next
        return False
            