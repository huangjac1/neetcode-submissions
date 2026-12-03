class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        res = []
        adj = {i:[] for i in range(numCourses)}

        for crs,pre in prerequisites:
            adj[crs].append(pre) #edge from crs to pre
        
        visiting = set()
        finished = set()

        def dfs(crs):
            if crs in visiting: #cycle detected
                return False
            if crs in finished: #if we already added this crs to the res path we can just return
                return True 
            visiting.add(crs)
            for preq in adj[crs]: 
                if not dfs(preq):
                    return False
            #valid path found without a cycle
            visiting.remove(crs) 
            finished.add(crs)
            res.append(crs)
            return True

        for crs in range(numCourses): #we go through all courses, if we find a cycle at some point we return []
            if not dfs(crs):
                return []
        
        return res
