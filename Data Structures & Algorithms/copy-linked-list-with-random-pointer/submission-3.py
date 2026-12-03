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
        if not head:
            return head
        
        oldtonew = {None:None}

        cur = head
        while cur:
            new = Node(cur.val)
            oldtonew[cur] = new
            cur = cur.next

        cur = head
        while cur:
            oldtonew[cur].next = oldtonew[cur.next]
            oldtonew[cur].random = oldtonew[cur.random]
            cur = cur.next
        
        return oldtonew[head]
