class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        cache = {}

        def dfs(i,buying):
            if i >= len(prices):
                return 0

            if (i,buying) in cache:
                return cache[(i,buying)]

            cooldown = dfs(i+1, buying) #choose to cooldown so we go next index and preserve buying state
            if buying:
                buy = dfs(i+1, not buying) - prices[i] #if we choose to buy we go next index with not buying state and decrease price by index i price
                cache[(i,buying)] = max(cooldown,buy)
            else:
                sell = dfs(i+2, True) + prices[i] #we choose to sell, we have to skip next index bc of cooldown, add price at index i
                cache[(i,buying)] = max(cooldown,sell)
            return cache[(i,buying)]
        return dfs(0,True)