class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]
        visited = set()
        res = 0
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        def dfs(node,par):
            if node in visited:
                return 
            visited.add(node)

            for nei in adj[node]:
                if nei == par:
                    continue
                dfs(nei,node)
        
        for i in range(n):
            if i not in visited:
                res +=1
                dfs(i,-1)
        return res

