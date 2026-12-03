class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        '''
        create adj list for course and all their preqs
        create indegree list to store amount of required preqs to take one class
        loop through indegree and add all classes that have 0 preqs to start removing connected edges
        pre src
        0 -> 1
        [1 0]
        {0:1}
        '''
        adj = {i:[] for i in range(numCourses)}
        indegree = [0] * numCourses
        q = deque()
        visited = set()
        for crs,pre in prerequisites:
            adj[crs].append(pre)
            indegree[pre]+=1
        for i in range(numCourses):
            if indegree[i] == 0:
                q.append(i)
                
        while q:
            crs = q.popleft() 
            visited.add(crs)
            for preq in adj[crs]:
                indegree[preq]-=1
                if indegree[preq] == 0:
                    q.append(preq)
        print(visited)
        return len(visited) == numCourses

        

        