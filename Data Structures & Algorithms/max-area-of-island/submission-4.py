class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows,cols = len(grid), len(grid[0])
        directions = [[0,-1],[0,1],[1,0],[-1,0]]
        maxArea = 0
        
        def areaOfIsland(r,c):
            if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] == 0:
                return 0
            grid[r][c] = 0
            res = 0
            for dr,dc in directions:
                res+= areaOfIsland(r+dr,c+dc)
            return 1 + res
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    maxArea = max(maxArea,areaOfIsland(r,c))
        return maxArea