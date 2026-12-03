class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        m,n = len(matrix), len(matrix[0])
        dp = {}
        directions = [(0,1),(0,-1),(1,0),(-1,0)]
        def dfs(r,c, prev):
            if r < 0 or c < 0 or r >= m or c >= n or matrix[r][c] <= prev:
                return 0
            
            if (r,c) in dp:
                return dp[(r,c)]
            res = 1
            for dr,dc in directions:
                res = max(res, dfs(r+dr,c+dc, matrix[r][c]) + 1)
            dp[(r,c)] = res
            return dp[(r,c)]
        
        for r in range(m):
            for c in range(n):
                dfs(r,c,-1)
        

        return max(dp.values())