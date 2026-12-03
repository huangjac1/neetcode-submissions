class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        adj = {i:[] for i in range(len(points))}

        for i in range(len(points)):
            x1,y1 = points[i]
            for j in range(i+1, len(points)):
                x2,y2 = points[j]
                distance = abs(x1-x2) + abs(y1-y2)
                adj[i].append((j, distance))
                adj[j].append((i, distance))

        minHeap = []
        heapq.heappush(minHeap, (0,0)) #push point 1 onto heap
        visited = set()
        minCost = 0
        while minHeap:
            print(minHeap)
            cost, point = heapq.heappop(minHeap)
            if point in visited:
                continue
            minCost += cost
            visited.add(point)
            for nei,c in adj[point]:
                if nei not in visited:       
                    heapq.heappush(minHeap,(c, nei))

        return minCost


        