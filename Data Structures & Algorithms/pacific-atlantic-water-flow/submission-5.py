class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows,cols = len(heights), len(heights[0])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        res = []
        
        def dfs(r,c,prev,visited):
            if r not in range(rows) or c not in range(cols) or (r,c) in visited or prev > heights[r][c]:
                return
            
            visited.add((r,c))
            for dx,dy in directions:
                dfs(r+dx,c+dy, heights[r][c], visited)
        
        pac, atl = set(), set()
        for r in range(rows):
            dfs(r, cols-1,float('-inf'), atl )
            dfs(r, 0, float('-inf'), pac)
        for c in range(cols):
            dfs(0, c, float('-inf'), pac)
            dfs(rows-1,c, float('-inf'),atl)
        
        for r in range(rows):
            for c in range(cols):
                if (r,c) in atl and (r,c) in pac:
                    res.append([r,c])
        return res
