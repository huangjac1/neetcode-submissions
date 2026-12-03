class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        indegree = [0] * (len(edges)+1)
        adj = defaultdict(list)
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
            indegree[v]+=1
            indegree[u]+=1

        q = deque()
        for i in range(1, len(edges)+1):
            if indegree[i] == 1:
                q.append(i)
    
        while q:
            node = q.popleft()
            indegree[node]-=1
            for nei in adj[node]:
                indegree[nei]-=1
                if indegree[nei] == 1:
                    q.append(nei)
        
        for u,v in reversed(edges):
            if indegree[u] > 0 and indegree[v] > 0:
                return [u,v]
        return []
