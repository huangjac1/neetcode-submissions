class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        n, m = len(matrix), len(matrix[0])
        memo = {}

        def dfs(r, c, last):
            if r < 0 or c < 0 or r >= n or c >= m or matrix[r][c] <= last:
                return 0

            if (r, c, last) in memo:
                return memo[(r, c, last)]

            memo[(r, c, last)] = 1
            memo[(r, c, last)] = (
                max(
                    dfs(r + 1, c, matrix[r][c]),
                    dfs(r - 1, c, matrix[r][c]),
                    dfs(r, c - 1, matrix[r][c]),
                    dfs(r, c + 1, matrix[r][c]),
                )
                + 1
            )

            return memo[(r, c, last)]

        res = 0

        for r in range(n):
            for c in range(m):
                res = max(res, dfs(r, c, float("-inf")))

        return res
