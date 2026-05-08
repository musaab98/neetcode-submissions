# Definition for singly-linked l.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        head = ListNode()
        curr = head
        l1, l2 = list1, list2
        while l1 or l2:
            if l1 and l2:
                if l1.val > l2.val:
                    curr.next = ListNode(l2.val)
                    curr = curr.next
                    l2 = l2.next
                else:
                    curr.next = ListNode(l1.val)
                    curr = curr.next
                    l1 = l1.next
                continue
            elif l1:
                curr.next = ListNode(l1.val)
                curr = curr.next
                l1 = l1.next
            elif l2:
                curr.next = ListNode(l2.val)
                curr = curr.next
                l2 = l2.next
        return head.next
                
