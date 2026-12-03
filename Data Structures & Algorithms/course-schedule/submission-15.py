class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        indegree = [0] * numCourses
        q = deque()
        adj = {i:[] for i in range(numCourses)}
        for crs,pre in prerequisites:
            adj[pre].append(crs)
            indegree[crs]+=1
        for n in range(numCourses):
            if indegree[n] == 0:
                q.append(n)

        while q:
            node = q.popleft()
            for nei in adj[node]:
                indegree[nei]-=1
                if indegree[nei]==0:
                    q.append(nei)
        
        for n in range(numCourses):
            if indegree[n] != 0:
                return False
        return True