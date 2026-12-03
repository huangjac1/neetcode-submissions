class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        adj = {point:[] for point in range(len(points))}
        for i in range(len(points)):
            x,y = points[i]
            for j in range(i+1, len(points)):
                x2,y2 = points[j]
                distance = abs(x-x2) + abs(y-y2)
                adj[i].append((j, distance))
                adj[j].append((i,distance))
        q = [(0,0)]
        heapq.heapify(q)
        visited = set()
        res = 0
        while q:
            cur_cost,node = heapq.heappop(q)
            if node in visited:
                continue
            visited.add(node)
            res+=cur_cost
            for nei, c in adj[node]:
                if nei not in visited:
                    heapq.heappush(q,(c,nei ) )
        return res