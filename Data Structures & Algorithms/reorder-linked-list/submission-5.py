# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        go to halfway, reverse second half
        then just repoint
        """

        slow, fast = head, head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        # now slow points right before middle point
        curr = slow.next
        slow.next = None
        prev = None
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        
        # now prev is at second list head
        l1, l2 = head, prev
        while l1 and l2:
            l1_next, l2_next = l1.next, l2.next
            l1.next, l2.next = l2, l1_next
            l1, l2 = l1_next, l2_next
        







            