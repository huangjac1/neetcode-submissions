"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        oldtocopy = {}
        def dfs(n):
            #if we already made a copy just return it
            if n in oldtocopy:
                return oldtocopy[n]
            #else make copy
            copy = Node(n.val)
            #add copy to our map of copies
            oldtocopy[n] = copy
            #do the same for neighbors of n
            for nei in n.neighbors:
                copy.neighbors.append(dfs(nei))

            return copy
        #if node is nonnull return copy unless return none
        return dfs(node) if node else None
