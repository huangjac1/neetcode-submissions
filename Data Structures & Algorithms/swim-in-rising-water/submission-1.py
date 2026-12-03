class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        rows,cols = len(grid), len(grid[0])
        visited = set()
        directions = [(0,1),(0,-1),(1,0),(-1,0)]
        minHeap = []
        heapq.heappush(minHeap, (grid[0][0],0,0)) # (cur_time, r, c)

        while minHeap:
            
            cur_time, row , col = heapq.heappop(minHeap)
            if (row,col) in visited:
                continue
            if row == rows-1 and col == cols-1:
                return cur_time
            visited.add((row,col))
            for dr,dc in directions:
                nr,nc = row + dr, col + dc
                if 0 <= nr < rows and 0 <= nc < cols and (nr,nc) not in visited:
                    heapq.heappush(minHeap, (max(cur_time,grid[nr][nc]),nr,nc))
