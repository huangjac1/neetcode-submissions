class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        #create map of courses and their preqs
        mp = {i:[] for i in range(numCourses)}
        #populate map with preqs
        for crs,preq in prerequisites:
            mp[crs].append(preq)
        #have visited set to determine cycles
        visited = set()
        #dfs to go through each node and determine if we can finish it
        def dfs(crs):
            if crs in visited: # cycle detected
                return False
            if mp[crs] == []:# if course has no more preqs we can return True or that we can finish the class
                return True 
            visited.add(crs) # add crs to visited set
            preqs = mp[crs]
            for preq in preqs: # we run the dfs on every preq to determine if they are finishable
                if not dfs(preq): # if a class in preqs returns not finishable we return false
                    return False
            #if we got here then that means all classes were finishable so we set the preqs of the crs to empty 
            mp[crs] = []
            #remove from visited to clean up
            visited.remove(crs)
            return True #if we got to this point then the current crs is finishable and no cycle was detected
        
        for crs in range(numCourses): #graphs may be disconnected so we check all start points 
            if not dfs(crs):
                return False
        return True
        
