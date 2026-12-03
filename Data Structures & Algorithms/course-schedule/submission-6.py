class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adjList = {i:[] for i in range(numCourses)}

        for crs,preq in prerequisites:
            adjList[crs].append(preq)
        visiting = set()
        def dfs(crs):
            if crs in visiting: #if a crs is its own preq - impossible to take
                return False
            if adjList[crs] == []:#if crs has no preqs - possible to take
                return True
            visiting.add(crs) #check current course
            for nei in adjList[crs]: #for all preqs
                if not dfs(nei): #check all their preqs to see if they are their owns preq
                    return False #if any of the preqs of crs are their own preqs (cycle)
                    #return false
            visiting.remove(crs) #we're done checking this crs
            return True
        
        for crs in range(numCourses):
            if not dfs(crs):
                return False
        return True