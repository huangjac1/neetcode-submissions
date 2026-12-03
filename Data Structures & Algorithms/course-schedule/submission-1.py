class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = {i:[] for i in range(numCourses)}
        for crs,pre in prerequisites:
            adj[crs].append(pre)
        visiting = set()

        def CS(c):
            if c in visiting:
                return False
            if adj[c] == []:
                return True

            visiting.add(c)
            for n in adj[c]:
                if not CS(n):
                    return False
            visiting.remove(c)
            adj[c] = []
            return True
            
        for c in range(numCourses):
            if not CS(c):
                return False
        return True