class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj = {i:[] for i in range(n)}
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        visit = set()
        q = deque([(0, -1)])  # (current node, parent node)
        
        while q:
            node, parent = q.popleft()
            if node in visit:
                return False
            visit.add(node)
            for nei in adj[node]:
                if nei == parent:
                    continue
                q.append((nei, node))
        
        return len(visit) == n