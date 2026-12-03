class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = defaultdict(list)
        for crs,pre in prerequisites:
            adj[pre].append(crs)
        visited = set()
        def dfs(i):
            if i in visited:
                return False
            visited.add(i)
            for nei in adj[i]:
                if not dfs(nei):
                    return False
            visited.remove(i)
            return True
        
        for i in range(numCourses):
            if not dfs(i):
                return False
        return True
