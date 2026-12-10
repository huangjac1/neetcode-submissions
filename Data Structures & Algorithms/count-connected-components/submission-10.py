class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adjlist = defaultdict(list)
        for u,v in edges:
            adjlist[u].append(v)
            adjlist[v].append(u)
        res = 0
        visited = set()
        def dfs(node, par):
            if node in visited:
                return
            visited.add(node)
            for nei in adjlist[node]:
                if nei == par:
                    continue
                dfs(nei,node)
        for i in range(n):

            if i not in visited:
                dfs(i,-1)
                res+=1
        return res

