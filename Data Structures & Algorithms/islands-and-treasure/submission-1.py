class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS,COLS = len(grid),len(grid[0])
        directions = [[0,-1],[0,1],[1,0],[-1,0]]
        visited = set()
        INF = 2147483647 
        q = deque()
        def dfs(r,c):
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or (r,c) in visited or grid[r][c] == -1:
                return
            visited.add((r,c))
            q.append()

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    q.append((r,c))
                    visited.add((r,c))
        dist = 0
        while q:
            for n in range(len(q)):
                r,c = q.popleft()
                grid[r][c] = dist
                for dr,dc in directions:
                    r1,c1 = r +dr, c +dc
                    if r1 < 0 or c1 < 0 or r1 >= ROWS or c1 >= COLS or (r1,c1) in visited or grid[r1][c1] == -1:
                        continue
                    visited.add((r1,c1))
                    q.append((r1,c1))
            dist+=1
        

