# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = 0
        curr = head
        while curr:
            curr = curr.next
            length += 1
        front = length - n
        
        curr2 = head
        while front > 1:
            curr2 = curr2.next
            front -= 1
        if front == 0:
            if length > 1:
                return head.next
            else:
                return None

        print(f"Removing: ", curr2.next.val)
        if curr2 and curr2.next:
            print("True")
            curr2.next = curr2.next.next
        else:
            curr2 = curr2.next

        return head
        