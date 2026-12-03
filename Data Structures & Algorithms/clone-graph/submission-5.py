"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        oldtonew = {}
        q = deque()
        q.append(node)
        oldtonew[node] = Node(node.val)

        while q:
            n = q.popleft()
            for nei in n.neighbors:
                if nei not in oldtonew:
                    oldtonew[nei] = Node(nei.val)
                    q.append(nei)
                oldtonew[n].neighbors.append(oldtonew[nei])
        return oldtonew[node]