class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = {i:[] for i in range(numCourses)}

        for crs,pre in prerequisites:
            adj[crs].append(pre) #edge from crs to pre
        
        visited = set()

        def dfs(crs):
            if crs in visited:
                return False
            if adj[crs] == []:
                return True
            visited.add(crs)

            for preq in adj[crs]: #go through dependecies and if any of them have a cycle we return False
                if not dfs(preq):
                    return False
            #if we get past this that means the path we took didn't have a cycle so we can mark it as complete
            adj[crs] = [] 
            visited.remove(crs)
            return True
        
        for crs in range(numCourses): #we run dfs on all courses in case we have disconnected components
            if not dfs(crs):
                return False
        return True
        