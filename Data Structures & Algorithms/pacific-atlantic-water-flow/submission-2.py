class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows,cols = len(heights), len(heights[0])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        res = []
        def dfs(r, c , visited, prevHeight):
            if r < 0 or r >= rows or c < 0 or c >= cols or heights[r][c] < prevHeight or (r,c) in visited:
                return
            visited.add((r,c))
            for dr,dc in directions:
                dfs(r+dr,c+dc, visited, heights[r][c])
            
        pac, atl = set(),set()
        for r in range(rows):
            dfs(r,0,pac, float('-inf'))
            dfs(r,cols-1,atl, float('-inf'))

        for c in range(cols):
            dfs(0,c,pac, float('-inf'))
            dfs(rows-1,c,atl, float('-inf'))

        for r in range(rows):
            for c in range(cols):
                if (r,c) in atl and (r,c) in pac:
                    res.append([r,c])
        
        return res