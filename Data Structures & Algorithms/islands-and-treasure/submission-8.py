class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = 2147483647 
        rows, cols = len(grid), len(grid[0])
        directions = [(0,1),(1,0),(-1,0),(0,-1)]

        visited = set()

        dq = deque()
        steps = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    dq.append((r,c))

        while dq:
            for _ in range(len(dq)):
                r,c = dq.popleft()      
                grid[r][c] = steps
                for dx,dy in directions:
                    if 0 <= r + dx < rows and 0 <= c + dy < cols and (r+dx,c+dy) not in visited and grid[r+dx][c+dy] == INF:
                        dq.append((r+dx, c+dy))
                        visited.add((r+dx,c+dy))
            steps+=1

                    
            
                
