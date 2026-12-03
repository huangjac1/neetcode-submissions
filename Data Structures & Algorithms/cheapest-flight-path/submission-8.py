class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adj = {i:[] for i in range(n)}
        for u,v,p in flights:
            adj[u].append((v,p))

        q = deque()
        q.append((0,src,0))
        visited = [float('inf')] * n
        while q:
            print(q)
            cost, node, stops = q.popleft()
            if stops > k:
                continue
            print(adj[node])
            for nei, c in adj[node]:
                if visited[nei] > cost + c:
                    visited[nei] = cost + c 
                    q.append((cost+c, nei,stops+1))
        return visited[dst] if visited[dst] != float('inf') else -1