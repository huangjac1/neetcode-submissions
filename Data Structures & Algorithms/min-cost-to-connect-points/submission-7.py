class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        adj = {i:[] for i in range(len(points))}

        for i in range(len(points)):
            x1,y1 = points[i]
            for j in range(i+1,len(points)):
                x2,y2 = points[j]    
                distance = abs(x1-x2) + abs(y1-y2)
                adj[i].append((j,distance))
                adj[j].append((i,distance))

        minHeap = []
        #cost, point
        heapq.heappush(minHeap, (0,0))
        visited = set()
        res = 0
        while minHeap:
            cur_cost, cur_point = heapq.heappop(minHeap)
            if cur_point in visited:
                continue
            visited.add(cur_point)
            res += cur_cost
            
            for nei, d in adj[cur_point]:
                if nei not in visited:
                    heapq.heappush(minHeap, ( d, nei))

        return res