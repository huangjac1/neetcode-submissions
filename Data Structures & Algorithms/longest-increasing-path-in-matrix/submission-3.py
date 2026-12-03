class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        dp = {}
        rows,cols = len(matrix), len(matrix[0])
        directions = [(0,1),(0,-1),(1,0),(-1,0)]
        def dfs(r,c,prev):
            if r < 0 or c < 0 or r >= rows or c >= cols or matrix[r][c] <= prev:
                return 0
            if (r,c,prev) in dp:
                return dp[(r,c,prev)]
            
            res = 1
            for dr,dc in directions:
                res = max(res, 1 + dfs(r+dr,c+dc, matrix[r][c]))

            dp[(r,c,prev)] = res 
            return dp[(r,c,prev)]

        longest = 0
        for r in range(rows):
            for c in range(cols):
                longest = max(longest,dfs(r,c,-1))
        return longest