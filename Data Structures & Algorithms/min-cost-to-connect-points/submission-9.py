class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        adjlist = defaultdict(list)
        for i in range(len(points)):
            x1,y1 = points[i]
            for j in range(i+1,len(points)):
                x2,y2 = points[j]    
                distance = abs(x1-x2) + abs(y1-y2)
                adjlist[i].append((j,distance))
                adjlist[j].append((i,distance))
        visited = set()
        minHeap = [(0,0)]
        res = 0
        while len(visited) < len(points):

            cost, node = heapq.heappop(minHeap)
            if node in visited:
                continue
            visited.add(node)
            res+=cost
            for nei,dist in adjlist[node]:
                if nei not in visited:
                    heapq.heappush(minHeap, (dist, nei))

        return res

