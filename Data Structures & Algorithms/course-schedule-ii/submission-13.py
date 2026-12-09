class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        indegree = [0] * numCourses
        prereq = {c: [] for c in range(numCourses)}
        for crs, pre in prerequisites:
            prereq[pre].append(crs)
            indegree[crs]+=1
        q = deque()
        for i in range(numCourses):
            if indegree[i] == 0:
                q.append(i)
        res = []
        while q:
            node = q.popleft()
            res.append(node)
            for nei in prereq[node]:
                indegree[nei]-=1
                if indegree[nei] ==0:
                    q.append(nei)
        print(res)


        
        return res if len(res) == numCourses else []