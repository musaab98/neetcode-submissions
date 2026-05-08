# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        sz = 0
        out = curr = head
        while curr:
            sz += 1
            curr = curr.next
        curr = head
        # edge case: remove first node
        if sz == n:
            return head.next
        # traverse to node before n
        for i in range(sz-n-1):
            curr = curr.next
        # skip n
        curr.next = curr.next.next
        return out





