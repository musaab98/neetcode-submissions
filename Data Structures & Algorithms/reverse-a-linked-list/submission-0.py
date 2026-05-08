# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        rhead = None
        curr = head
        while curr:
            temp = ListNode(curr.val, rhead)
            rhead = temp
            curr = curr.next
        return rhead








