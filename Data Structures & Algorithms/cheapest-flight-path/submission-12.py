class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        prices = [float("inf")] * n
        prices[src] = 0

        q = deque([src])

        for i in range(k+1):
            temp = prices.copy()
            for s,d,p in flights:
                if prices[s] == float("inf"):
                    continue
                if temp[d] > prices[s] + p:
                    temp[d] = prices[s] + p
        
            prices = temp
        
        return prices[dst] if prices[dst] != float("inf") else -1
