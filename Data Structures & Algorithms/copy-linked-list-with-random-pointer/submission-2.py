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
        if head is None:
            return None
        oldtonew = {None:None}

        cur = head
        while cur:
            new = Node(cur.val)
            oldtonew[cur] = new
            cur = cur.next
        
        cur = head
        while cur:
            n = oldtonew[cur]
            n.next = oldtonew[cur.next]
            n.random = oldtonew[cur.random]
            cur = cur.next
        
        return oldtonew[head]