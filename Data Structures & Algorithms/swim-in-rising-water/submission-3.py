class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        visited = set()
        directions = [(1,0), (-1,0), (0,1), (0,-1)]
        n,m = len(grid), len(grid[0])
        minHeap = [(grid[0][0],0,0)]
        while minHeap:
            for _ in range(len(minHeap)):
                h,r,c = heapq.heappop(minHeap)
                if (r,c) in visited:
                    continue
                visited.add((r,c))
                if r == n-1 and c == m-1:
                    return h
                for dx,dy in directions:
                    nr,nc = r+dx, c+dy
                    if 0 <= nr < n and 0 <= nc < m and (nr,nc) not in visited:
                        heapq.heappush(minHeap, (max(h,grid[nr][nc]),nr,nc))
