class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        '''
        dfs through everynode and add to a visited set
        if there is a node that isnt part of one after the last recursive call, thats the start of another component
        '''
        adj = {i:[] for i in range(n)}
        res = 0
        visited = set()
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)

        def dfs(node):
            if node in visited:
                return 
            
            visited.add(node)
            for nei in adj[node]:
                dfs(nei)
            
        for i in range(n):
            if i not in visited:
                res+=1
                dfs(i)
        return res
