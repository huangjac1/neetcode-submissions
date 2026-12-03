class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        #adj list
        mp = {i:[] for i in range(n)}

        for u,v in edges: # since this graph/tree is undirected we must add edges for both ways
            mp[u].append(v)
            mp[v].append(u)
        res = 0
        visited = set() #visited set 
        def dfs(i): #we pass in prev to check for cycles
            for n in mp[i]:
                if n not in visited:
                    visited.add(n)
                    dfs(n)

        for i in range(n):
            if i not in visited:
                dfs(i)
                res+=1

        return res
            
            