class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        adj = {i:[] for i in range(len(points))}
        #create adj list for all points and their distance between each other
        for i in range(len(points)):
            x1,y1 = points[i]
            for j in range(i+1,len(points)):
                x2,y2 = points[j]
                distance = abs(x1-x2) + abs(y1-y2)
                adj[i].append((distance,j))
                adj[j].append((distance,i))

        res = 0
        visited = set()
        #min heap based on distance and point
        minHeap = []
        heapq.heappush(minHeap,(0,0)) #start at origin
        while len(visited) < len(points):
            #get min distance and its point
            distance,point = heapq.heappop(minHeap)
            #if we already visited just skip it 
            if point in visited:
                continue
            #update distance and visited with our point
            res+=distance
            visited.add(point)
            #visit all neighbors 
            for d,nei in adj[point]:
                if nei not in visited:
                    heapq.heappush(minHeap,(d,nei))
        return res



