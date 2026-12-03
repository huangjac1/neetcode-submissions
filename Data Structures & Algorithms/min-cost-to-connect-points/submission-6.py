class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        adj = {i:[] for i in range(n)}

        for i in range(n):
            x1,y1 = points[i]
            for j in range(i+1,n):
                x2,y2 = points[j]
                dist = abs(y2-y1) + abs(x2-x1)
                adj[i].append((j,dist))
                adj[j].append((i,dist))
        minHeap = []
        heapq.heappush(minHeap, (0,0))
        visited = set()
        res = 0
        #at every point we want to add dist to all others to heap, but only add the smallest
        while minHeap:
            cost, node = heapq.heappop(minHeap)

            if node in visited:
                continue
            visited.add(node)
            res+=cost
            if len(visited) == n:
                return res
            for nei,c in adj[node]:
                if nei not in visited:
                    heapq.heappush(minHeap, ( c, nei))
