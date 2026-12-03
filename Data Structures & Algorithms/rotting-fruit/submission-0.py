class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows,cols = len(grid), len(grid[0])
        totaltime,totalFresh = 0,0
        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        q = deque() #bfs from where the rotting fruit are from
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    totalFresh +=1 #count of fresh fruits
                elif grid[r][c] == 2:
                    q.append((r,c)) #add all the rotten nodes

        while q and totalFresh:
            for i in range(len(q)):
                row,col = q.popleft()

                for dr,dc in directions:
                    nr,nc = row + dr, col + dc
                    if nr < 0 or nc < 0 or nr >= rows or nc >= cols or grid[nr][nc] != 1:
                        continue
                    grid[nr][nc] = 2
                    q.append((nr,nc))
                    totalFresh-=1

            totaltime+=1
        print(totalFresh)
        return totaltime if totalFresh == 0 else -1