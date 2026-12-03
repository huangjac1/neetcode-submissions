class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        prices = [float('inf')] * n
        prices[src] = 0 #at src we have paid nothing

        for i in range(k+1): #we want to do k+1 times because k is amount of stops inbetween src and dst but we adding edges
            newPrices = prices.copy() # snapshot the old prices
            for s,d,c in flights: # for src, dest and price between 
                if prices[s] == float('inf'): #this means we've never been here or there is no path currently
                    continue
                if prices[s] + c < newPrices[d]: #for every possible flight out of s to d we want to keep the one that is the lowest c
                    newPrices[d] = prices[s] + c
            prices = newPrices #update prices since we arent with one "bfs" iteration
        return prices[dst] if prices[dst] != float('inf') else -1