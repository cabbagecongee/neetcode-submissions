# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # get second half
        f, s = head, head
        while f and f.next:
            s = s.next
            f = f.next.next
        
        # reverse second half, starting at s + 1
        l2 = s.next
        prev = None
        s.next = None
        while l2:
            tmp = l2.next
            l2.next = prev
            prev = l2
            l2 = tmp
        
        # merge two lists, starting at head and s.next
        dummy = ListNode()
        curr = dummy
        l2 = prev
        
        while head and l2:
            curr.next = head
            head = head.next
            curr = curr.next
            curr.next = l2
            l2 = l2.next
            curr = curr.next

        if head:
            curr.next = head
        elif l2:
            curr.next = l2
                    