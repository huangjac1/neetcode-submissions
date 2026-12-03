class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = {i: [] for i in range(numCourses)}
        for crs, pre in prerequisites:
            adj[crs].append(pre)

        visited = set()
        finished = set()
        def dfs(node):
            if node in visited:
                return False
            if node in finished:
                return True
            
            visited.add(node)
            for nei in adj[node]:
                if not dfs(nei):
                    return False
            visited.remove(node)
            finished.add(node)
            return True

        for i in range(numCourses):
            if not dfs(i):
                return False
        return True