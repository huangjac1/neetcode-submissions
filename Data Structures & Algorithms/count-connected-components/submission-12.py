class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        res = 0
        visited = set()
        adjlist = defaultdict(list)
        for u,v in edges:
            adjlist[u].append(v)
            adjlist[v].append(u)
        

        def dfs(i):
            if i in visited:
                return
            visited.add(i)
            for nei in adjlist[i]:
                if nei not in visited:
                    dfs(nei)
        res = 0
        for i in range(n):
            if i not in visited:
                dfs(i)
                res+=1
        
        return res
            
