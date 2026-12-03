class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        #adj list
        mp = {i:[] for i in range(n)}

        for u,v in edges: # since this graph/tree is undirected we must add edges for both ways
            mp[u].append(v)
            mp[v].append(u)
        visited = set() #visited set 
        def dfs(i,prev): #we pass in prev to check for cycles
            if i in visited: #if we already seen then there is a cycle/loop
                return False
            visited.add(i)
            
            # go through adj list
            for n in mp[i]:
                if n == prev: #if edge goes backwards we just skip
                    continue
                if not dfs(n,i): #if there is a cycle/loop for any of the neighbors we return false
                    return False
            return True

        return dfs(0,-1) and len(visited) == n #we start with -1 as prev bc it will always be != to node, 
        # if the amount of visited nodes is not equal to number of total nodes then we know theres a missing edge.
            