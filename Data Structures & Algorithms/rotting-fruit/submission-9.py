class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q = deque()
        directions = [(0,1),(0,-1), (1,0),(-1,0)]
        rows,cols = len(grid), len(grid[0])
        fresh = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fresh+=1
                if grid[r][c] == 2:
                    q.append((r,c))
        time = 0
        while q and fresh:
            
            for _ in range(len(q)):
                r,c = q.popleft()
                
                for dx,dy in directions:
                    if 0 <= r +dx < rows and 0 <= c +dy < cols and grid[r+dx][c+dy] == 1:
                        grid[r+dx][c+dy] = 2
                        q.append((r+dx, c+dy))
                        fresh-=1

            time+=1
                        
                        
                
                
        return time if fresh == 0 else -1
                    