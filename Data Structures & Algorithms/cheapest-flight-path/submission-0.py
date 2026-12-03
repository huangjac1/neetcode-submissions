class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        prices = [float('inf')] * n
        prices[src] = 0
        for i in range(k+1):
            newPrices = prices.copy()
            for s,d,c in flights:
                if prices[s] == float('inf'): #if src is inf then that means we never went there before
                    continue
                if prices[s] + c < newPrices[d]:
                    newPrices[d] = prices[s] + c
            prices = newPrices
        return prices[dst] if prices[dst] != float('inf') else -1        

