class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows,cols = len(grid), len(grid[0])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        INF = 2147483647
        visited = set()
        q = deque()
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    q.append((r,c))
                    visited.add((r,c))
        dist = 0
        while q:
            for i in range(len(q)):
                row,col = q.popleft()
                grid[row][col] = dist
                for dr,dc in directions:
                    nr,nc = row + dr, col+dc
                    if nr < 0 or nc < 0 or nr >= rows or nc >= cols or grid[nr][nc] == -1 or (nr,nc) in visited:
                        continue
                    visited.add((nr,nc))
                    q.append((nr,nc))
            dist+=1
                    