"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        # make normal linked list 
        curr = head
        newHead = None
        nodes = {}
        while curr:
            nodes[curr] = Node(curr.val)
            if curr == head:
                newHead = nodes[curr]
            curr = curr.next
        curr = head
        while curr:
            node = nodes[curr]
            if curr.next:
                node.next = nodes[curr.next]
            if curr.random:
                node.random = nodes[curr.random]
            curr = curr.next

        return newHead
                