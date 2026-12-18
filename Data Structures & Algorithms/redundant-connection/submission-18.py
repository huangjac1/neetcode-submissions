class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        adjlist = defaultdict(list)
        indegree = [0] * (len(edges)+1)
        for u,v in edges:
            adjlist[u].append(v)
            adjlist[v].append(u)
            indegree[u]+=1
            indegree[v]+=1
        
        q = deque()
        for i in range(len(indegree)):
            if indegree[i] == 1:
                q.append(i)
        
        while q:

            for _ in range(len(q)):
                node = q.popleft()
                indegree[node]-=1

                for nei in adjlist[node]:
                    indegree[nei]-=1
                    if indegree[nei] == 1:
                        q.append(nei)
        

        for u,v in reversed(edges):
            if indegree[u] > 1 and indegree[v] > 1:
                return [u,v]
        
