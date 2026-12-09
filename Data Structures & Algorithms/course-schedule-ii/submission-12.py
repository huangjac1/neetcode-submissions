class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        indegree = [0] * numCourses
        adjlist = [[] for i in range(numCourses)]
        for a,b in prerequisites:
            indegree[b] +=1
            adjlist[a].append(b)
        q=deque()
        for n in range(numCourses):
            if indegree[n] == 0:
                q.append(n)
        complete = []
        while q:
            node = q.popleft()
            complete.append(node)
            for nei in adjlist[node]:
                indegree[nei]-=1
                if indegree[nei] == 0:
                    q.append(nei)
                    
                    
        return complete[::-1] if len(complete) == numCourses else []
                    
        

