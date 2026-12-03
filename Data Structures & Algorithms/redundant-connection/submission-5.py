class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        adj  = {i:[] for i in range(len(edges)+1)}
        indegree = [0] * (len(edges)+1)
        q = deque()
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
            indegree[v]+=1
            indegree[u]+=1
        for i in range(1,len(indegree)):
            if indegree[i] == 1: #if node i has only 1 incoming edge we want to remove it
                q.append(i)
        print(indegree)
        while q:
            node = q.popleft() #grab first node from queue
            indegree[node]-=1 #"remove the edge"
            for nei in adj[node]:
                indegree[nei]-=1 #remove edge from all neighbors
                if indegree[nei] == 1: #if that neighbor is left with only 1 incoming edge we also want to add it to queue to remove
                    q.append(nei)
        for u,v in reversed(edges):
            if indegree[u] >= 2 and indegree[v] > 1:
                return [u,v]
        print(indegree)
        return []
        


        
