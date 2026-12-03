class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = {i:[] for i in range(numCourses)}
        indegree = [0] * numCourses
        q = deque()
        visited = set()
        res = []
        for src,dst in prerequisites:
            adj[src].append(dst)
            indegree[dst]+=1

        for i in range(numCourses):
            if indegree[i] == 0:
                q.append(i)

        print(indegree)
        while q:
            node = q.popleft()
            res.append(node)
            for nei in adj[node]:
                indegree[nei] -=1
                if indegree[nei] == 0:
                    q.append(nei)

        return res[::-1] if len(res) == numCourses else []