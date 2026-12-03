class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        res = 0
        directions = [(0,1),(1,0),(0,-1),(-1,0)]
        rows,cols = len(grid), len(grid[0])
        visited = set()
        def bt(i,j):
            if i < 0 or j < 0 or i >= rows or j >= cols or grid[i][j] == '0' or (i,j) in visited:
                return
            
            visited.add((i,j))
            grid[i][j] = '0'

            for x,y in directions:
                bt(i+x,j+y)
        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '1':
                    res+=1
                    bt(r,c)
        return res