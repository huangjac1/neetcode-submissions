class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        
        dp = {}

        def dfs(i, total):
            if total == 0 :
                return 1
            if i >= len(coins):
                return 0
            
            if (i,total) in dp:
                return dp[(i,total)]

            dp[(i,total)] = 0
            if total > 0:
                dp[(i,total)] = dfs(i+1,total)
                dp[(i,total)] += dfs(i, total - coins[i])
            
            return dp[(i,total)]

        return dfs(0,amount)