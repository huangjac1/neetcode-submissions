class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = defaultdict(list)
        for crs,pre in prerequisites:
            adj[crs].append(pre)

        visiting = set()
        finished = set()
        res = []

        def dfs(i):
            if i in visiting:
                return False
            if i in finished:
                return True
            visiting.add(i)
            for nei in adj[i]:
                if not dfs(nei):
                    return False
            visiting.remove(i)
            res.append(i)
            finished.add(i)
            return True

        for i in range(numCourses):
            if not dfs(i):
                return []
        return res