class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        indegree = [0] * numCourses
        adj = {i:[] for i in range(numCourses)}
        res = []
        q = deque()
        for crs,pre in prerequisites:
            adj[crs].append(pre)
            indegree[pre]+=1
        for i in range(numCourses):
            if indegree[i] == 0:
                q.append(i)
        
        while q:
            course = q.popleft()
            res.append(course)
            for nei in adj[course]:
                indegree[nei]-=1
                if indegree[nei] == 0:
                    q.append(nei)
            
        return res[::-1] if len(res) == numCourses else []
