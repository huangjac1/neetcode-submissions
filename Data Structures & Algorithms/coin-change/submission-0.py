class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [amount + 1] * (amount + 1) #create dp of array 0-amt + 1 bc we use 0 as base case and build from it
        dp[0] = 0 #amt +1 is just a default val

        for a in range(1, amount + 1): #we get the amnt of coins it takes for all amounts up to given amount 1-amnt
            for c in coins: # go through each coin to find the amnt of coins we need 
                if a - c >= 0: #if we didnt hit 0 then that means we havent gotten a total = to amount yet
                    dp[a] = min(dp[a], 1 + dp[a - c]) #so we set dp[a] to the lesser of dp[a] or 1 + dp[a-c] 
        return dp[amount] if dp[amount] != amount + 1 else -1 #i.e if c = 3 and c = 7 then min(dp[7], 1 (1 coin value of 3) + dp(4))