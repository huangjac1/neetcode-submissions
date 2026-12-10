class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adjlist = defaultdict(list)
        for u,v in edges:
            adjlist[u].append(v)
            adjlist[v].append(u)
        res = 0
        visited = set()
        def dfs(node):
            if node in visited:
                return
            visited.add(node)
            for nei in adjlist[node]:
                dfs(nei)
        for i in range(n):

            if i not in visited:
                dfs(i)
                res+=1
        return res

