class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        memo = defaultdict()
        
        def dfs(i, buy):

            if i >= len(prices):
                return 0

            if (i, buy) in memo:
                return memo[(i,buy)]

            if buy:
                memo[(i, buy)] =  max(dfs(i+1, not buy) - prices[i], dfs(i+1, buy))
            else:
                memo[(i, buy)] = max(dfs(i+2, not buy) + prices[i], dfs(i+1, buy))
            
            return memo[(i,buy)]
        
        return dfs(0, True)
