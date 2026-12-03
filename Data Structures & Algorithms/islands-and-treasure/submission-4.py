class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        '''
        multisource bfs from treasure chests
        '''
        INF = 2147483647 
        rows,cols = len(grid),len(grid[0])
        directions = [[0,1],[0,-1],[1,0],[-1,0]]
        q = deque()
        #initiliaze deque with all treasure chests
        distance = 0 #initial distance will be 0
        visited = set() #visited set to avoid backtracking
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    q.append((r,c))
                    visited.add((r,c))

        while q:
            for _ in range(len(q)):
                r,c = q.popleft()
                grid[r][c] = distance
                for dr,dc in directions:
                    nr, nc = r+dr, c+dc
                    #if out of bounds, visited or is untraversable we skip
                    if nr < 0 or nr >= rows or nc < 0 or nc >= cols or grid[nr][nc] == -1 or (nr,nc) in visited:
                        continue
                    visited.add((nr,nc))
                    q.append((nr,nc))
            distance+=1
        

