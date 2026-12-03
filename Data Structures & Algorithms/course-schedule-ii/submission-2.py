class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        res = [] #resulting order
        adj = {i:[] for i in range(numCourses)}
        for crs,pre in prerequisites: #adj list for crs and pre
            adj[crs].append(pre)
        visiting = set() #current running dfs
        finished = set() #courses we completed already

        def dfs(crs):
            if crs in finished: #if we already finished crs return True or if adj[crs] ==[]
                return True
            if crs in visiting: #if there is a cycle (crs is pre of itself)
                return False
            visiting.add(crs) #add crs to running dfs

            for pre in adj[crs]:
                if not dfs(pre):#check all pre of current crs
                    return False
            visiting.remove(crs) #remove from visiting
            finished.add(crs) #if we made it here then this crs is able to finished
            res.append(crs) #add to result array
            return True
        for i in range(numCourses): #if there is a course that cant be finished 
            #there
            if not dfs(i):
                return []

        return res
            