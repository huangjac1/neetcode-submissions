class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        
        cache = {}

        def dp(i,total):
            if i >= len(coins):
                return 0
            if total == 0:
                return 1
            
            if (i,total) in cache:
                return cache[(i,total)]

            cache[(i,total)] = 0
            if total > 0:
                cache[(i,total)] += dp(i+1, total)
                cache[(i,total)] +=  dp(i, total - coins[i])
            
            return cache[(i,total)]
        
        return dp(0,amount)