class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adjlist = defaultdict(list)
        indegree = [0] * numCourses

        for u,v in prerequisites:
            adjlist[v].append(u)
            indegree[u]+=1
        
        q = deque()
        visited = set()
        for i in range(numCourses):
            if indegree[i] == 0:
                q.append(i)
        
        while q:

            for _ in range(len(q)):
                node = q.popleft()
                indegree[node]-=1
                visited.add(node)
                for nei in adjlist[node]:
                    if nei not in visited:
                        indegree[nei]-=1
                    if indegree[nei] == 0:
                        q.append(nei)
        
        return len(visited) == numCourses