class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adj = {i:[] for i in range(n)}
        for u,v,p in flights:
            adj[u].append((v,p))

        q = deque()
        q.append((0,src,0))
        visited = [float('inf')] * n
        while q:

            price, node, stops = q.popleft()
            if stops > k:
                continue
            for nei,p in adj[node]:
                if visited[nei] > price + p:
                    visited[nei] = price + p
                    q.append((price + p, nei, stops+1))

        return visited[dst] if visited[dst] != float('inf') else -1