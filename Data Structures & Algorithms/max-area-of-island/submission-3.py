class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()
        maxArea = 0
        def dfs(r,c):
            #if visited or out of bounds, or water cell then we return back up without adding 1
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or (r,c) in visited or grid[r][c] == 0:
                return 0
            #add visited
            visited.add((r,c))
            #each direction we successfully traverse we add 1 to the area
            return 1 + dfs(r-1,c) + dfs(r+1,c) + dfs(r,c-1) + dfs(r,c+1)

        #depending on starting island we find the maxArea of each island
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    maxArea = max(maxArea ,dfs(r,c))
        return maxArea
