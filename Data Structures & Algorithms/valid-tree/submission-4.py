class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        '''
        valid tree = no cycles but since its undirected if nei == nei's parent we continue
        if we finish traversal and we visited all nodes its valid tree
        '''
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        visited = set()
        q = deque()
        q.append((0,-1)) #append root (0)
        visited.add(0)
        while q:
            node, par = q.popleft()

            for nei in adj[node]:
                if nei == par:
                    continue
                if nei in visited:
                    return False
                else:
                    q.append((nei,node))
                    visited.add(nei)
        
        return len(visited) == n