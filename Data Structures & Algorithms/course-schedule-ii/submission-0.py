class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        #map to store courses and their preqs
        mp = {i:[] for i in range(numCourses)}
        for crs,preq in prerequisites:
            mp[crs].append(preq)

        visited,cycle = set(), set()
        res = []
        def dfs(crs):
            if crs in cycle: #if we go through the graph and eventually reach the crs again, 
            #then we have a cycle and we cant finish all courses
                return False
            if crs in visited: #visited means we already added the course into the result output list
                return True
            #add crs to cycle set to track cycle
            cycle.add(crs)
            preqs = mp[crs]
            for preq in preqs: #run cycle check on all preqs for given course 
                if dfs(preq) == False: #if we find a cycle then we can never do all crses
                    return False
            cycle.remove(crs) #after we return backwards we want to remove from cycle 
            visited.add(crs) # we want to add to visited to show we already added to resutl
            res.append(crs)#append crs to result
            return True
        for c in range(numCourses): #we want to check all start points incase we have disconnected nodes
            if dfs(c) == False: #this means a cycle was in one of the disconnected graphs so we have to return []
                return []
        return res
