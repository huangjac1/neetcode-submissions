class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = defaultdict(list)

        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        visited = set()
        def dfs(i):
            if i in visited:
                return 
            visited.add(i)
            for nei in adj[i]:
                dfs(nei)
        res = 0
        for i in range(n):
            if i not in visited:
                dfs(i)
                res+=1
            
        return res