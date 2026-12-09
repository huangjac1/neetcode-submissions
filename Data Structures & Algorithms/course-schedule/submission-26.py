class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adjlist = defaultdict(list)

        for a,b in prerequisites:
            adjlist[a].append(b)
        visited = set()
        def dfs(node):
            if node in visited:
                return False
            if adjlist[node] == []:
                return True
            visited.add(node)
            for nei in adjlist[node]:
                if not dfs(nei):
                    return False
            visited.remove(node)
            adjlist[node] = []
            return True
        for c in range(numCourses):
            if not dfs(c):
                return False
        return True