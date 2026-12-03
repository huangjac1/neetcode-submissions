class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:

        dp = {0:0}

        def dfs(total):
            if total == 0:
                return 0

            if total in dp:
                return dp[total]
            
            coint_count = float('inf')
            for c in coins:
                if total - c >= 0:
                    coint_count = min(coint_count, dfs(total-c) + 1) 

            dp[total] = coint_count
            return dp[total]
        
        dfs(amount)  
        print(dp) 
        return dp[amount] if dp[amount] != float('inf') else -1