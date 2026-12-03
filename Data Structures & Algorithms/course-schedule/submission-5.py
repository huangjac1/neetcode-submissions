class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adjList = {i:[] for i in range(numCourses)}

        for crs,preq in prerequisites:
            adjList[crs].append(preq)
        visiting = set()
        def dfs(crs):
            if crs in visiting:
                return False
            if adjList[crs] == []:
                return True
            visiting.add(crs)
            for nei in adjList[crs]:
                if not dfs(nei):
                    return False
            visiting.remove(crs)
            adjList[crs] = []
            
            return True
            
            
        for crs in range(numCourses):
            if not dfs(crs):
                return False
        return True