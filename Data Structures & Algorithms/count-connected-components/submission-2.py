class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        #create dict to store neighbors for each vertice
        neighbors = {i:[] for i in range(n)}
        res = 0
        visited = set()
        #fill neighbors
        for u,v in edges:
            neighbors[u].append(v)
            neighbors[v].append(u)
        def dfs(p):  #go through the point and all its nei and neis of nei
            for nei in neighbors[p]:
                if nei not in visited:
                    visited.add(nei) #add everything to visited set
                    dfs(nei)

        for p in range(n): #all connected points should already be in visited
            if p not in visited: #so if we ever find one not in visited that means its a different connected
                visited.add(p)
                dfs(p)
                res+=1
        return res