class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) > n-1:
            return False
        adjlist = defaultdict(list)

        for u,v in edges:
            adjlist[u].append(v)
            adjlist[v].append(u)
        visited = set()
        def dfs(node, par):

            if node in visited:
                return False
            
            visited.add(node)
            for nei in adjlist[node]:
                if nei == par:
                    continue
                if not dfs(nei, node):
                    return False

            return True
        dfs(0,-1)
        return len(visited) == n 