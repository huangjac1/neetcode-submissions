class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adj = {i:[] for i in range(n)}

        for s,d,price in flights:
            adj[s].append((d,price))
        prices = [float('inf')] * n
        q = deque()
        q.append((src,0,0))

        while q:
            print(q)
            node, prc, stops = q.popleft()
            if stops > k:
                continue
            for nei,p in adj[node]:
                newprice = p + prc
                if prices[nei] > newprice:
                    prices[nei] = newprice
                    q.append((nei,newprice, stops+1))

        return prices[dst] if prices[dst] != float('inf') else -1
        
