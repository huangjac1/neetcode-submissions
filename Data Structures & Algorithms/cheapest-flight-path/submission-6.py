class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adj = {i:[] for i in range(n)}

        for u,v,cost in flights:
            adj[u].append((v,cost))
            
        q = deque()
        q.append((0,src,0))
        prices = [float("inf")] * n
        prices[src] = 0
        while q:
            print(q)
            price,node,stops = q.popleft()
            if stops > k:
                continue
            for nei,p in adj[node]:
                newP = p + price
                if newP < prices[nei]:
                    prices[nei] = newP
                    q.append((newP,nei,stops+1))

        print(prices)
        return prices[dst] if prices[dst] != float('inf') else -1