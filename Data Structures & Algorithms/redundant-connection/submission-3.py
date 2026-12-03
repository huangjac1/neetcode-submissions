class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        adj  = {i:[] for i in range(len(edges)+1)}
        indegree = [0] * (len(edges)+1)
        q = deque()
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
            indegree[u]+=1
            indegree[v]+=1
        print(indegree)
        q = deque()
        for i in range(1, len(edges) + 1):
            if indegree[i] == 1:
                q.append(i) #add all nodes with 1 incoming edge
        while q:
            node = q.popleft()
            indegree[node]-=1
            for nei in adj[node]:
                indegree[nei]-=1
                if indegree[nei] == 1:
                    q.append(nei)
        print(indegree)
        for u,v in reversed(edges):
            if indegree[u] >=2 and indegree[v] > 0:
                return [u,v]

        return []

        
