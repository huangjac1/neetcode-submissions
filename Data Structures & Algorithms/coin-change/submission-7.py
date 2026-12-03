class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = {}

        def dfs(amount):
            if amount == 0:
                return 0
            if amount in dp:
                return dp[amount]
            
            dp[amount] = float('inf')
            for c in coins:
                if amount - c >= 0:
                    dp[amount] = min(dp[amount], dfs(amount-c) + 1)
            
            return dp[amount]
        
        mincoins = dfs(amount)
        return mincoins if mincoins != float('inf') else -1
        