class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adjlist = defaultdict(list)
        indegree = [0] * numCourses
        for a,b in prerequisites:
            adjlist[b].append(a)
            indegree[a]+=1
        
        q = deque()

        for a in range(numCourses):
            if indegree[a] == 0:
                q.append(a)
        crs = []
        while q:
            node = q.popleft()
            crs.append(node)
            for nei in adjlist[node]:
                indegree[nei]-=1
                if indegree[nei] == 0:
                    q.append(nei)
        
        return crs if len(crs) == numCourses else []