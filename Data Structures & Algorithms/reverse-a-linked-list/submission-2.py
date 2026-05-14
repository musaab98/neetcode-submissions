# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        out = None
        curr = head
        while curr:
            out = ListNode(curr.val, out)
            curr = curr.next
        return out













